#!/usr/bin/env python3
"""校验 Agent Skill 的结构约定（本库标准入口 skill-creator 的配套机检工具）。

单技能：
    python scripts/validate_skill.py "D:\\开发\\skill\\00-通用技能\\技能创建"
    退出码 0 = 只有 WARN 或全过；1 = 有 FAIL；2 = 用法/路径错误。

全库：
    python scripts/validate_skill.py --library D:\\开发\\skill
    python scripts/validate_skill.py --library D:\\开发\\skill --out out.csv
    默认打印汇总；给了 --out 才写 CSV（utf-8-sig，Excel 可直接打开）。

检查项
    FAIL  frontmatter 可解析；name 必填且匹配 ^[a-z0-9-]{1,64}$；
          description 必填且不超过 1024 字符；相对链接/图片目标存在；
          全库扫描时 name 重名。
    WARN  description 说话人不是第三人称；缺「触发词」/「Use when」；
          when-not-to-use 缺失（本库约定必填，旧技能兼容）；
          正文超过 500 行或少于 10 行；references 文件里再引相对 md（应一层深）；
          全库扫描时 description 两两相似（difflib >= 0.7 或字符二元组 Jaccard >= 0.5）。

只读：不修改任何文件。启发式检查，结果需人判断，WARN 不阻断发布。
"""

from __future__ import annotations

import argparse
import csv
import difflib
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

FAIL = "FAIL"
WARN = "WARN"

NAME_RE = re.compile(r"^[a-z0-9-]{1,64}$")
DESC_MAX = 1024
BODY_MAX = 500
BODY_MIN = 10
SIM_RATIO = 0.70
SIM_JACCARD = 0.50
PRINT_LIMIT = 40

POV_PREFIX_RE = re.compile(
    r"^(?:I\s|I['’]|You\s+can\b|You\s+may\b|你可以|我可以|本技能可以)", re.IGNORECASE
)
TRIGGER_HINT_RE = re.compile(r"触发词|use\s+when", re.IGNORECASE)

LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(\s*(?P<target>[^)\n]*)\)")
FENCE_RE = re.compile(r"^\s{0,3}(?P<marker>```+|~~~+)")
EXTERNAL_PREFIXES = (
    "http://", "https://", "mailto:", "tel:", "data:", "file://",
    "ftp://", "//", "javascript:", "news:", "sms:",
)
DRIVE_RE = re.compile(r"^[A-Za-z]:[\\/]")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")  # plugin://、skill:、vscode: 等宿主协议


# --------------------------------------------------------------------------- #
# 结果模型
# --------------------------------------------------------------------------- #
@dataclass
class Finding:
    severity: str
    code: str
    message: str
    skill: str = ""
    file: str = ""
    line: int = 0


class FrontmatterError(ValueError):
    pass


# --------------------------------------------------------------------------- #
# frontmatter（YAML 子集：够用就好，不引第三方库）
# --------------------------------------------------------------------------- #
def split_frontmatter(text: str) -> tuple[list[str], str, int]:
    """返回 (frontmatter 行, 正文, 正文起始行号)。"""
    lines = text.splitlines()
    if not lines:
        raise FrontmatterError("文件为空")
    if lines[0].strip() != "---":
        raise FrontmatterError("首行不是 --- ，缺少 frontmatter")
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            return lines[1:idx], "\n".join(lines[idx + 1:]), idx + 2
    raise FrontmatterError("frontmatter 没有结束标记 ---")


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        quote = value[0]
        body = value[1:-1]
        if quote == '"':
            body = body.replace('\\"', '"').replace("\\\\", "\\")
            body = body.replace("\\n", "\n").replace("\\t", "\t")
        else:
            body = body.replace("''", "'")
        return body.strip()
    return value


def parse_frontmatter(lines: list[str]) -> dict[str, str]:
    """容错版 YAML 子集：顶层 `key: value`；嵌套块（metadata:/- 列表）折进上一个键；| > 按行。"""
    data: dict[str, str] = {}
    current: str | None = None
    chunks: list[str] = []
    block_mode = False

    def commit() -> None:
        nonlocal current, chunks, block_mode
        if current is None:
            return
        joined = ("\n".join(chunks) if block_mode else " ".join(c for c in chunks if c)).strip()
        if joined or current not in data:
            data[current] = joined
        current, chunks, block_mode = None, [], False

    for raw in lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw[0] in " \t":
            if current is None:
                raise FrontmatterError(f"缩进行没有所属的键：{stripped}")
            chunks.append(stripped)
            continue
        if ":" not in raw:
            raise FrontmatterError(f"无法解析的 frontmatter 行：{stripped}")
        commit()
        head, rest = raw.split(":", 1)
        current = head.strip()
        if not current or not re.fullmatch(r"[A-Za-z0-9_.-]+", current):
            raise FrontmatterError(f"键名不合法：{head!r}")
        rest = rest.strip()
        block_mode = rest[:1] in ("|", ">")
        chunks = [] if block_mode else ([_unquote(rest)] if rest else [])
    commit()
    return data


# --------------------------------------------------------------------------- #
# 链接
# --------------------------------------------------------------------------- #
def iter_links(path: Path) -> list[tuple[int, str]]:
    """返回 [(行号, 原始 target)]；跳过围栏代码块。"""
    text = path.read_text(encoding="utf-8-sig", errors="replace")
    found: list[tuple[int, str]] = []
    in_fence = False
    fence = ""
    for lineno, line in enumerate(text.splitlines(), 1):
        match = FENCE_RE.match(line)
        if match:
            marker = match.group("marker")
            if not in_fence:
                in_fence, fence = True, marker[:3]
            elif marker.startswith(fence):
                in_fence = False
            continue
        if in_fence:
            continue
        for lm in LINK_RE.finditer(line):
            found.append((lineno, lm.group("target")))
    return found


def classify_target(raw: str) -> tuple[str | None, str]:
    """返回 (跳过原因或 None, 归一化目标)。None 表示需要检查存在性。"""
    target = raw.strip()
    if not target:
        return "empty", ""
    # 模板占位符优先：<skill-name>/SKILL.md、<路径 占位.md>、{{name}}.md
    if "<" in target or ">" in target or "{{" in target or "}}" in target:
        return "placeholder", target
    parts = target.split()
    target = parts[0] if parts else ""
    if not target:
        return "empty", ""
    low = target.lower()
    if low.startswith(EXTERNAL_PREFIXES):
        return "external", target
    if target.startswith("#"):
        return "anchor", target
    if target.startswith("/") or DRIVE_RE.match(target) or target.startswith("\\\\"):
        return "absolute", target
    if SCHEME_RE.match(target):
        return "external", target
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return "anchor", ""
    return None, unquote(target)


# --------------------------------------------------------------------------- #
# 单技能检查
# --------------------------------------------------------------------------- #
def read_text(path: Path) -> str | None:
    raw = path.read_bytes()
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return None


def check_skill(skill_dir: Path, display: str) -> tuple[list[Finding], dict]:
    findings: list[Finding] = []
    info: dict = {"name": "", "description": "", "dir": display}

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        findings.append(Finding(FAIL, "SKILL_MISSING", "目录里没有 SKILL.md", display))
        return findings, info

    text = read_text(skill_md)
    if text is None:
        findings.append(
            Finding(FAIL, "ENCODING", "SKILL.md 不是 UTF-8（本库统一 UTF-8）", display, "SKILL.md", 1)
        )
        return findings, info

    try:
        fm_lines, body, body_start = split_frontmatter(text)
        meta = parse_frontmatter(fm_lines)
    except FrontmatterError as exc:
        findings.append(Finding(FAIL, "FRONTMATTER_INVALID", str(exc), display, "SKILL.md", 1))
        return findings, info

    fm_line: dict[str, int] = {}
    for offset, line in enumerate(fm_lines, start=2):
        key_match = re.match(r"([A-Za-z0-9_.-]+)\s*:", line)
        if key_match:
            fm_line.setdefault(key_match.group(1), offset)
    fallback_line = max(body_start - 1, 2)
    name_line = fm_line.get("name", fallback_line)
    desc_line = fm_line.get("description", fallback_line)

    name = (meta.get("name") or "").strip()
    description = (meta.get("description") or "").strip()
    info["name"], info["description"] = name, description

    if not name:
        findings.append(Finding(FAIL, "NAME_MISSING", "frontmatter 缺 name", display, "SKILL.md", name_line))
    elif not NAME_RE.match(name):
        if any(ord(ch) > 127 for ch in name):
            # 合集入口/中文目录入口允许中文 name；叶子技能仍应是 slug
            findings.append(
                Finding(
                    WARN, "NAME_NON_ASCII",
                    f"name={name!r} 含非 ASCII 字符；合集入口可接受，叶子技能应改为小写连字符 slug",
                    display, "SKILL.md", name_line,
                )
            )
        else:
            findings.append(
                Finding(
                    FAIL, "NAME_INVALID",
                    f"name={name!r} 不符合 ^[a-z0-9-]{{1,64}}$（小写字母/数字/连字符，1-64 位）",
                    display, "SKILL.md", name_line,
                )
            )

    if not description:
        findings.append(
            Finding(FAIL, "DESC_MISSING", "frontmatter 缺 description", display, "SKILL.md", desc_line)
        )
    else:
        if len(description) > DESC_MAX:
            findings.append(
                Finding(
                    FAIL, "DESC_TOO_LONG",
                    f"description {len(description)} 字符，超过 {DESC_MAX}",
                    display, "SKILL.md", desc_line,
                )
            )
        if POV_PREFIX_RE.match(description):
            findings.append(
                Finding(
                    WARN, "DESC_POV",
                    "description 以第一/第二人称开头，应改第三人称（改写：能力 + 触发场景）",
                    display, "SKILL.md", desc_line,
                )
            )
        if not TRIGGER_HINT_RE.search(description):
            findings.append(
                Finding(
                    WARN, "DESC_NO_TRIGGER",
                    "description 里没有「触发词」也没有「Use when」，检索命中率会低",
                    display, "SKILL.md", desc_line,
                )
            )

    if not (meta.get("when-not-to-use") or "").strip():
        findings.append(
            Finding(
                WARN, "WNTU_MISSING",
                "缺 when-not-to-use（本库约定必填：写不适用场景 + 该找谁）",
                display, "SKILL.md", fallback_line,
            )
        )

    body_lines = len(body.rstrip("\n").splitlines()) if body.strip() else 0
    if body_lines > BODY_MAX:
        findings.append(
            Finding(
                WARN, "BODY_TOO_LONG",
                f"正文 {body_lines} 行，超过 {BODY_MAX} 行；长内容应拆到 references/",
                display, "SKILL.md", body_start,
            )
        )
    if body_lines < BODY_MIN:
        findings.append(
            Finding(
                WARN, "BODY_TOO_SHORT",
                f"正文只有 {body_lines} 行（< {BODY_MIN}），可能缺判断依据或只是占位",
                display, "SKILL.md", body_start,
            )
        )

    findings.extend(check_links(skill_dir, skill_md, display))
    findings.extend(check_nested_refs(skill_dir, skill_md, display))
    return findings, info


def check_links(skill_dir: Path, md: Path, display: str) -> list[Finding]:
    findings: list[Finding] = []
    for lineno, raw in iter_links(md):
        reason, target = classify_target(raw)
        if reason is not None:
            continue
        resolved = (md.parent / target)
        if not resolved.exists():
            target_posix = target.replace("\\", "/").lstrip("./")
            if target_posix.startswith("upstream/"):
                findings.append(
                    Finding(
                        WARN, "LINK_CONDITIONAL",
                        f"引用安装后才存在的 upstream 文件：{target}（首次使用先跑安装脚本，属条件链接）",
                        display, md.relative_to(skill_dir).as_posix() if md.is_relative_to(skill_dir) else md.name,
                        lineno,
                    )
                )
            else:
                findings.append(
                    Finding(
                        FAIL, "LINK_MISSING",
                        f"相对引用不存在：{target}",
                        display, md.relative_to(skill_dir).as_posix() if md.is_relative_to(skill_dir) else md.name,
                        lineno,
                    )
                )
    return findings


def check_nested_refs(skill_dir: Path, md: Path, display: str) -> list[Finding]:
    """SKILL.md 指向的 references/*.md 里再出现相对 md 链接 → WARN（应一层深）。"""
    findings: list[Finding] = []
    entry_md = skill_dir.resolve() / "SKILL.md"
    seen: set[Path] = set()
    for _, raw in iter_links(md):
        reason, target = classify_target(raw)
        if reason is not None:
            continue
        target_path = (md.parent / target).resolve()
        if not target_path.is_file() or target_path.suffix.lower() != ".md":
            continue
        try:
            rel = target_path.relative_to(skill_dir.resolve())
        except ValueError:
            continue
        if rel.parts[:1] != ("references",) or target_path in seen:
            continue
        seen.add(target_path)
        reported: set[str] = set()
        for lineno, nested_raw in iter_links(target_path):
            reason2, nested = classify_target(nested_raw)
            if reason2 is not None:
                continue
            nested_path = (target_path.parent / nested)
            if nested_path.suffix.lower() != ".md" and not nested.endswith("/"):
                continue
            try:
                if nested_path.resolve() == entry_md:
                    continue  # 指回 SKILL.md 是导航，不算嵌套
            except OSError:
                pass
            if nested in reported:
                continue
            reported.add(nested)
            findings.append(
                Finding(
                    WARN, "NESTED_REF",
                    f"{rel.as_posix()} 里又引了 {nested}；agent 会预览半截文件，应只从 SKILL.md 引一层",
                    display, rel.as_posix(), lineno,
                )
            )
    return findings


# --------------------------------------------------------------------------- #
# 全库检查
# --------------------------------------------------------------------------- #
def is_reparse_point(path: Path) -> bool:
    """junction / 符号链接：本库的 13-外部开源资源 是活仓库镜像，kb.ps1 不收，这里同一口径不进去。"""
    try:
        if path.is_symlink():
            return True
        return bool(getattr(path.lstat(), "st_file_attributes", 0) & 0x400)
    except OSError:
        return False


def discover_skills(root: Path) -> list[tuple[str, Path]]:
    """返回 [(相对目录, 绝对目录)]：<root>/<分类>/<技能>/ 与 <分类>/<合集>/{skills,experts}/<技能>/。"""
    found: list[tuple[str, Path]] = []

    def subdirs(base: Path) -> list[Path]:
        return sorted(
            p for p in base.iterdir()
            if p.is_dir() and not p.name.startswith(".") and not is_reparse_point(p)
        )

    for category in subdirs(root):
        if (category / "SKILL.md").is_file():
            found.append((category.name, category))
        for child in subdirs(category):
            if (child / "SKILL.md").is_file():
                found.append((f"{category.name}/{child.name}", child))
            for container in ("skills", "experts"):
                inner = child / container
                if not inner.is_dir() or is_reparse_point(inner):
                    continue
                for grand in subdirs(inner):
                    if (grand / "SKILL.md").is_file():
                        found.append((f"{category.name}/{child.name}/{container}/{grand.name}", grand))
    return found


def normalize_desc(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"触发词|trigger\s*words?|use\s+when", "", text)
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", text)


def shingles(text: str) -> set[str]:
    """英文按词、中文按二元组：避免长英文描述共享虚词就误判相似。"""
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"触发词|trigger\s*words?|use\s+when", "", text)
    words = set(re.findall(r"[a-z0-9]+", text))
    cjk = re.sub(r"[^\u4e00-\u9fff]", "", text)
    grams = {cjk[i:i + 2] for i in range(len(cjk) - 1)}
    return words | grams


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    inter = len(a & b)
    union = len(a) + len(b) - inter
    return inter / union if union else 0.0


def check_library(root: Path) -> tuple[list[Finding], list[dict], list[tuple[str, str, float, float]]]:
    findings: list[Finding] = []
    infos: list[dict] = []
    skills = discover_skills(root)
    if not skills:
        raise SystemExit(f"错误：{root} 下没找到技能目录（期望 <分类>/<技能>/SKILL.md）")

    for rel, path in skills:
        skill_findings, info = check_skill(path, rel)
        info["findings"] = len(skill_findings)
        findings.extend(skill_findings)
        infos.append(info)

    # 重名
    by_name: dict[str, list[dict]] = {}
    for info in infos:
        if info["name"]:
            by_name.setdefault(info["name"].lower(), []).append(info)
    for lowered, group in by_name.items():
        if len(group) < 2:
            continue
        for info in group:
            others = ", ".join(i["dir"] for i in group if i is not info)
            findings.append(
                Finding(
                    FAIL, "DUP_NAME",
                    f"name={info['name']!r} 与 {others} 重名；索引按 name 定位，会互相遮蔽",
                    info["dir"], "SKILL.md", 1,
                )
            )

    # 描述相似
    pool = [
        (info["dir"], info["name"] or info["dir"], normalize_desc(info["description"]))
        for info in infos
        if info["description"]
    ]
    grams = [shingles(info["description"]) for info in infos if info["description"]]
    similar: list[tuple[str, str, float, float]] = []
    for i in range(len(pool)):
        a_dir, a_name, a_text = pool[i]
        matcher = difflib.SequenceMatcher(None, a_text, "", autojunk=False)
        for j in range(i + 1, len(pool)):
            b_dir, b_name, b_text = pool[j]
            score_j = jaccard(grams[i], grams[j])
            score_r = 0.0
            if len(a_text) > 3 and len(b_text) > 3:
                matcher.set_seq2(b_text)
                if matcher.real_quick_ratio() >= SIM_RATIO and matcher.quick_ratio() >= SIM_RATIO:
                    score_r = matcher.ratio()
            if score_j >= SIM_JACCARD or score_r >= SIM_RATIO:
                similar.append((a_dir, b_dir, score_r, score_j))
                findings.append(
                    Finding(
                        WARN, "DESC_SIMILAR",
                        f"与 {b_dir} 的描述相似（difflib={score_r:.2f}, jaccard={score_j:.2f}）；"
                        "触发场景可能重叠，择一收窄",
                        a_dir, "SKILL.md", 1,
                    )
                )
    similar.sort(key=lambda item: (-item[2], -item[3]))
    return findings, infos, similar


# --------------------------------------------------------------------------- #
# 输出
# --------------------------------------------------------------------------- #
def write_csv(path: Path, findings: list[Finding]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["skill_dir", "severity", "code", "message", "file", "line"])
        for f in sorted(findings, key=lambda x: (x.skill, x.severity != FAIL, x.code, x.line)):
            writer.writerow([f.skill, f.severity, f.code, f.message, f.file, f.line])


def print_skill_report(display: str, info: dict, findings: list[Finding]) -> None:
    fails = [f for f in findings if f.severity == FAIL]
    warns = [f for f in findings if f.severity == WARN]
    print(f"技能：{display}")
    print(f"  name        : {info.get('name') or '(缺)'}")
    desc = info.get("description") or ""
    print(f"  description : {desc[:60] + ('…' if len(desc) > 60 else '') or '(缺)'}")
    print(f"  结果        : {len(fails)} FAIL / {len(warns)} WARN")
    if not findings:
        print("  ✅ 全部通过")
        return
    ordered = sorted(findings, key=lambda x: (x.severity != FAIL, x.code, x.line))
    shown = ordered[:PRINT_LIMIT]
    for f in shown:
        loc = f"{f.file}:{f.line}" if f.file else "-"
        print(f"  {f.severity:<4} [{f.code}] {loc}  {f.message}")
    if len(ordered) > len(shown):
        print(f"  … 还有 {len(ordered) - len(shown)} 条同类问题；全量明细用 --library <库根> --out <csv> 导出")


def print_library_summary(root: Path, infos: list[dict], findings: list[Finding],
                          similar: list[tuple[str, str, float, float]], csv_path: Path | None) -> None:
    fails = [f for f in findings if f.severity == FAIL]
    warns = [f for f in findings if f.severity == WARN]
    fail_skills = {f.skill for f in fails}
    warn_skills = {f.skill for f in warns}
    print(f"技能库：{root}")
    print(f"扫描技能：{len(infos)} 个")
    print(f"结论：{len(fails)} FAIL（涉及 {len(fail_skills)} 个技能） / {len(warns)} WARN（涉及 {len(warn_skills)} 个技能）")
    print(f"全过的技能：{len(infos) - len(fail_skills | warn_skills)} 个")

    codes: dict[str, int] = {}
    for f in findings:
        codes[f"{f.severity}/{f.code}"] = codes.get(f"{f.severity}/{f.code}", 0) + 1
    if codes:
        print("\n按检查项：")
        for key, count in sorted(codes.items(), key=lambda kv: -kv[1]):
            print(f"  {count:>4}  {key}")

    per_skill: dict[str, int] = {}
    per_skill_fail: dict[str, int] = {}
    for f in findings:
        per_skill[f.skill] = per_skill.get(f.skill, 0) + 1
        if f.severity == FAIL:
            per_skill_fail[f.skill] = per_skill_fail.get(f.skill, 0) + 1
    if per_skill:
        print("\n最多问题的 10 个技能：")
        ranked = sorted(per_skill.items(), key=lambda kv: (-per_skill_fail.get(kv[0], 0), -kv[1], kv[0]))
        for skill, total in ranked[:10]:
            print(f"  {total:>4} 条（FAIL {per_skill_fail.get(skill, 0)}）  {skill}")

    if similar:
        print(f"\n描述相似对：{len(similar)} 组（前 10）")
        for a, b, ratio, jac in similar[:10]:
            print(f"  difflib={ratio:.2f} jaccard={jac:.2f}  {a}  <->  {b}")

    if csv_path is not None:
        write_csv(csv_path, findings)
        print(f"\nCSV 已写入：{csv_path}（{len(findings)} 行，utf-8-sig）")
    print("\n提示：WARN 需人工判断，不阻断发布；FAIL 必须清零。")


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validate_skill.py",
        description="校验 Agent Skill 结构与资源引用（本库写技能标准入口的配套检查）。只读，不改文件。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "示例：\n"
            '  python scripts/validate_skill.py "D:\\开发\\skill\\00-通用技能\\技能创建"\n'
            "  python scripts/validate_skill.py --library D:\\开发\\skill\n"
            "  python scripts/validate_skill.py --library D:\\开发\\skill --out 技能体检.csv\n"
            "\n"
            "退出码：0 = 无 FAIL（WARN 可以有）；1 = 有 FAIL；2 = 用法或路径错误。\n"
            "检测项见文件头 docstring；名相似度阈值 difflib>=0.70 或 Jaccard>=0.50。\n"
        ),
    )
    parser.add_argument("skill_dir", nargs="?", metavar="<技能目录>",
                        help="单个技能目录（含 SKILL.md）")
    parser.add_argument("--library", metavar="<库根目录>",
                        help="扫描整个技能库（布局 <分类>/<技能>/SKILL.md）")
    parser.add_argument("--out", metavar="<csv路径>",
                        help="全库扫描时把明细写入 CSV（utf-8-sig）；不给只打印汇总")
    return parser


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.skill_dir and not args.library:
        parser.error("需要 <技能目录> 或 --library <库根目录>")
    if args.skill_dir and args.library:
        parser.error("<技能目录> 与 --library 只能二选一")

    if args.skill_dir:
        skill_dir = Path(args.skill_dir).expanduser()
        if not skill_dir.is_dir():
            print(f"错误：{skill_dir} 不是目录", file=sys.stderr)
            return 2
        if args.out:
            print("提示：--out 只用于 --library，单技能模式忽略。", file=sys.stderr)
        findings, info = check_skill(skill_dir, str(skill_dir))
        print_skill_report(str(skill_dir), info, findings)
        return 1 if any(f.severity == FAIL for f in findings) else 0

    root = Path(args.library).expanduser()
    if not root.is_dir():
        print(f"错误：{root} 不是目录", file=sys.stderr)
        return 2
    findings, infos, similar = check_library(root)
    csv_path = Path(args.out).expanduser() if args.out else None
    print_library_summary(root, infos, findings, similar, csv_path)
    return 1 if any(f.severity == FAIL for f in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())
