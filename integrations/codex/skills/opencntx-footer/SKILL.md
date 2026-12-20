---
name: opencntx-footer
description: Use when the user explicitly asks for an OPENCNTX continuation card or footer, or explicitly invokes this skill. Preserve the active task, evidence links, next step, and measured session context.
---

# OPENCNTX Continuation Card

Use this card only when the user explicitly requests a continuation card or
footer, or explicitly invokes this skill. Do not add it to ordinary responses
by default. Match the user's response language. Use English labels in English
prose and the corresponding localized labels in other reply languages:

```md
**Assignment:** <current request, linked to its existing task note when present>
**Status:** <verified status>
**Now:** <verified result or current step>
**Then:** <next bounded step, linked to its current roadmap/evidence when present>

---

**Chat:** <measured size or not measured> · **Tokens:** <measured value or not measured> · **Model:** <active model> · **Proposal:** <task-based next action or no further action>
```

Translate labels and unavailable-value text to match the reply language.

## Keep the card useful and factual

- Before filling it, use the conversation and active project's instructions,
  current task record, roadmap, and evidence. Prefer links to the most recently
  updated relevant assignment and the live roadmap so the next turn can resume
  quickly.
- Use Markdown links only for existing files or verified URLs. If no durable
  assignment note exists, say the assignment comes from this conversation;
  do not invent a note, roadmap, status, or link.
- `Chat` may use the exact transcript file-size measurement injected by the
  Codex hook. That value is measured at prompt submission.
- If the current prompt includes `Trusted values for this turn`, copy its
  measured `Chat` and `Model` values exactly. They come from the current hook
  event. Translate an unavailable-value placeholder to the reply language. Do
  not substitute another session's value or a temporary state file.
- `Tokens` may use only the latest recognized `token_count` telemetry record
  in the transcript supplied to the current hook event. The hook extracts
  `total_token_usage.total_tokens` from that record and formats it
  like `≈12,3M`. This is cumulative session token usage as of the
  latest record at prompt submission; it may not include the answer being
  written. It is not account usage or remaining context capacity. Do not infer
  or estimate a count. Codex documents that the transcript format can change,
  so if the record is missing, malformed, unsupported, or unbound, use
  `Tokens: not measured`, translated to match the reply language. A fresh session's first
  prompt may have no completed-turn token record yet; `not measured` is then
  expected, and a later prompt can use the latest available record.
- `Model` is the active model from current runtime telemetry, or
  `not reliably available`, translated to match the reply language when needed.
  Never infer it from saved configuration. `Proposal` recommends the next
  useful task action. It does not choose or switch a model. If no follow-up is
  useful, use `no further action`, translated to match the reply language.
- Keep each field short. `Status`, `Now`, and `Then` describe different things:
  verified task state, the current result, and the next action.
- Put the card after the answer. A required `<oai-mem-citation>` block may
  follow; preserve it unchanged after the card.

## No automatic Stop repair

The OPENCNTX adapter uses `UserPromptSubmit` to supply the footer contract and
this turn's measured values. It intentionally does not register a `Stop` hook:
Codex would create a separate assistant continuation to repair a rejected
card. Include the card in the original answer and copy the current trusted
measured values exactly. Translate unavailable-value placeholders to match the
reply language.

## Exact output

Do not add or enforce a card when the user requests exact-only output or the
response is machine-only JSON, CSV, or code. Preserve the requested output.
Requests for a brief answer, short reply, or one sentence are not exact-only by
themselves. When this skill is explicitly requested, keep the prose concise and
include the card unless the user asks for exact-only output or the response is
machine-only JSON, CSV, or code. For mixed prose and code, put the card after
the prose and outside code fences.
