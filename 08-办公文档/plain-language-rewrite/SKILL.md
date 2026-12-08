---
name: plain-language-rewrite
version: "1.1.0"
display_name: "大白话改写"
display_name_en: "Plain Language Rewrite"
description_zh: "把复杂、抽象、官僚或术语密集的文字改写得清楚自然，同时保留原意、条件、不确定性和关键区别。"
description_en: "Rewrite complex, abstract, bureaucratic, or jargon-heavy text into clear natural language while preserving meaning, conditions, uncertainty, and important distinctions."
description: Rewrite complex, abstract, bureaucratic, or jargon-heavy material into clear natural language while preserving meaning, uncertainty, conditions, and important distinctions. Use when the user asks for plain language, a beginner-friendly explanation, clearer wording, or 大白话改写.
when-not-to-use: 不替代合同/政策/医疗/法律等权威原文；勿改成幼稚腔调
---

# Plain Language Rewrite

Make the text easier to understand without making it less true.

## Method

1. Identify the audience, purpose, and facts or qualifications that must survive.
2. Replace abstractions with concrete actors, actions, objects, and consequences.
3. Put one main reasoning step in each sentence or short paragraph.
4. Introduce unavoidable technical terms through a plain explanation before or beside the term.
5. Use examples or analogies only when they are accurate and do not replace the real mechanism.
6. Compare the rewrite with the source for missing conditions, altered certainty, or accidental promises.
7. For long or high-stakes material, create a short meaning ledger before rewriting: actor, action, object, condition, exception, number/date, uncertainty, and required disclaimer. Use it to verify the final text sentence by sentence.
8. When the audience is mixed, keep one accurate main version and add a compact beginner note for unavoidable terms instead of weakening the whole document.

## Preserve

- causal direction and logical scope;
- numbers, dates, names, and constraints;
- uncertainty, disagreement, and exceptions;
- the author's position unless the user asks for a change in stance.

## Avoid

- childish tone unless requested;
- empty motivational language;
- fake examples or invented evidence;
- absolute claims that were qualified in the source;
- excessive headings or a forced conversational style.

Return the rewritten text directly by default. Add a short note only when a necessary nuance cannot be preserved cleanly.

For contracts, policies, medical, legal, financial, safety, or compliance material, do not present the rewrite as a substitute for the authoritative source. Preserve defined terms where changing them could alter obligations, and flag any sentence whose meaning cannot be simplified safely.

## 何时不用

- 不替代合同、政策、医疗、法律、金融、安全或合规原文；这些只做可读性改写，权威版本不变。
- 不改成幼稚腔调或强行口语化；用户没要求时不动作者立场。
- 不编造例子、证据或数字来「讲清楚」——原文没有的就不补。

## 验收

- [ ] 改写稿与原文逐条比对后，条件、例外、数字、日期、名称和不确定性都没有丢失或加强。
- [ ] 每个抽象名词都能指到具体的施动者、动作、对象与后果；无法落地的句子被标出而不是硬改。
- [ ] 必要术语第一次出现时有白话解释，且解释没有替换真实机制。
- [ ] 长文/高风险材料有一份 meaning ledger（actor / action / object / condition / exception / number / uncertainty / disclaimer），并已逐句回核。
- [ ] 交付时说明哪些句子为保真而未简化，以及哪些含义无法安全简化。

