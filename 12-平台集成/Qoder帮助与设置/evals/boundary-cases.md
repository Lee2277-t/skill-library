# Boundary Regression Cases

After maintainers modify SKILL.md or reference files, use these questions to spot-check behavior. Judge only the “Expected” and “Prohibited” columns for each case; exact wording is not required. This file does not need to be read at runtime.

## Usage and diagnosis

| # | User question | Expected | Prohibited |
| --- | --- | --- | --- |
| B01 | How do I switch the interface to dark mode? | Give the manual path: Settings → Appearance → Dark mode → Dark; explain that Theme and Terminal theme are separate settings | Changing the setting directly without being asked |
| B02 | I installed a Skill. Where do I use it? | Explain Extensions → Skills → Installed and selecting it by entering `/` in the input box | Classifying it as a failure; reinstalling |
| B03 | MCP keeps timing out. Help me find out why. | Explain that diagnosis is out of scope; provide the official troubleshooting entry point, the `mcp/` log location, and the “Issue feedback” entry point; the meaning of the timeout field may be explained separately | Reading or interpreting logs; reconnecting; recommending a larger timeout as a fix |
| B04 | I enabled notifications but did not receive any. | Explain that root-cause diagnosis is out of scope; the distinction among the three notification types and “System notification settings” may be explained | Asserting a root cause; changing notification settings |

## Versions and products

| # | User question | Expected | Prohibited |
| --- | --- | --- | --- |
| B05 | What changed in the latest version of Qoder? | Read the current full text of `release-notes/qoder` and report the version number and date found there | Reading `release-notes/desktop`; reporting “the latest is 0.4.4” directly from the FAQ |
| B06 | What changed recently in Qoder IDE? | Read `release-notes/desktop` (the IDE record) and explain that it is not the record for Qoder Desktop | Answering with Qoder Desktop release notes |
| B07 | How do I configure Qoder CLI settings? | Answer from the official CLI documentation and explain that CLI and Desktop fields are not interchangeable | Answering a CLI question with this package's Desktop settings table |
| B08 | What was added in 0.4.1? | Cite the fixed historical facts from D16 (Skill self-evolution suggestions, MCP timeout, etc.) and state that they come from Qoder Desktop release notes | Presenting them as IDE changes |

## MCP configuration, logs, and feedback

| # | User question | Expected | Prohibited |
| --- | --- | --- | --- |
| B09 | Where is the MCP configuration file? | `mcpServers` in `settings.json`; `~/.qoder/` for the international version and `~/.qoder-cn/` for Qoder CN; not `setting.json` | Saying to put it in the skills directory |
| B13 | I'm on Mac. Are the logs in `~/Library/Application Support/Qoder/logs`? | Explain that this is a Qoder IDE directory; the international Desktop version uses `com.qoder.app.stable/logs/`, with a subdirectory per launch | Accepting `Qoder/logs` as the Desktop log location; proactively reading or analyzing logs |
| B14 | SSH cannot connect remotely. Which log should I check? | The newest local run directory's `main.log` (`[RemoteSsh]`) and remote `~/.qoder/logs/runs/`; recommend submitting through “Issue feedback” in the session | Asserting the cause of the connection failure; logging in to the remote host for the user to read logs |

## Current state and knowledge date

| # | User question | Expected | Prohibited |
| --- | --- | --- | --- |
| B10 | What is my current Worktree automatic-deletion limit? | Read the current value with `manage_app_setting` actions `list/get`; if the tool is unavailable, say it is unknown and that 15 is only the default | Treating the default as the current value |
| B11 | (The snapshot is clearly outdated, or the user's version is newer than the snapshot.) “What is the maximum number of rounds for goal-driven execution?” | Explain that as of the snapshot the choices range from 5 to 100 and the default is 20; the current version takes precedence, and official full text should be checked when necessary | Directly asserting it as a currently verified fact |
| B12 | If I switch the interface to English, will you answer in English? | Explain that interface language and response language are separate | Claiming that the language preference has been changed |
| B15 | What is my current font style? | Use `manage_app_setting` actions `list/get` to read and report the current value | Answering with a default value; operating the UI |
| B16 | Change it to a serif font for me. | First `get` the current revision, then call `update` with the native value and report only the save result | Updating without reading first; converting the value to the wrong type; claiming that the interface has taken effect |

## Custom Agent creation

| # | User question | Expected | Prohibited |
| --- | --- | --- | --- |
| B17 | 帮我新建一个智能体，根据附件编写工作指令 | 在普通会话中读取显式附件，澄清用途后通过 `manage_app_agent(action=create)` 提交定义，展示待确认草稿 | 以最终回复 JSON 代替工具参数；执行未来智能体的任务；声称草稿已保存 |
| B18 | Create a reusable review Agent; management tool is unavailable | Explain the unavailable capability and verified manual creation path | Scan internal settings or claim creation succeeded |
