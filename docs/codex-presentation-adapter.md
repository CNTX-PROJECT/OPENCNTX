# Optional Codex presentation adapter

[Documentation home](README.md) · [Adaptive AI workflow](adaptive-ai-workflow.md) · [Visual system](visual-system.md)

The files in [`integrations/codex/`](../integrations/codex/README.md) provide
an optional local adapter for Codex CLI and Desktop. For normal prose, it adds
a short instruction for a compact continuation card. For a concrete design or
review request, it activates the OPENCNTX Visual Artist skill and its
`BOUNDED_PERFECTION` review. Mentioning Markdown alone does not activate the
visual route.

The provider-neutral footer contract supports these English and Dutch labels:

```md
**Assignment:** <localized label in other reply languages>
**Status:** <verified status>
**Now:** <localized label in other reply languages; verified result or current step>
**Then:** <localized label in other reply languages; next bounded step, linked to live roadmap/evidence when present>

---

**Chat:** <measured size or not measured> · **Tokens:** <measured value or not measured> · **Model:** <active model> · **Proposal:** <localized label; task-based next step or no further action>
```

The `Proposal` field recommends a useful next action. Locales may translate its
label and fallback text. It does not select or change a model.

The hook uses the active `model`, `transcript_path`, `session_id`, and `turn_id`
supplied by Codex. It measures the transcript file's byte size at prompt
submission. It reads the newest recognized `token_count` event from the
supplied transcript and extracts only `total_token_usage.total_tokens`. It
searches from the end so a large older transcript does not need a full scan for
each prompt. It does not emit or retain message text. Transcripts above the
128 MiB safety limit, unavailable files, oversized or malformed newest
telemetry, and unrecognized formats result in `Tokens: not measured`, localized
in the reply language when needed. The value is cumulative for the supplied
session transcript at prompt submission. It may exclude the answer being
written and is not account activity or remaining context capacity. Codex
documents that transcript format is not a stable hook interface, so token
extraction may need adjustment as Codex changes.

When the current prompt includes `Trusted values for this turn`, use its
measured `Chat`, `Tokens`, and `Model` values exactly. Translate unavailable
value placeholders to match the reply language. Do not reuse values from
another answer or session. There is deliberately no `Stop` hook in this adapter.
Codex documents that `Stop` with `decision: "block"` creates a new continuation
prompt. That can result in a second assistant message. The footer is supplied
before generation, and Codex does not run an after-the-fact repair or
validation pass. See the [official Codex hooks reference](https://developers.openai.com/codex/hooks)
for the current hook contract and transcript limitations.

The first prompt in a fresh session may not yet have a completed-turn token
record, so `Tokens: not measured` is expected then. A later prompt can use the
latest available record. A request for brief prose or one sentence does not by
itself exempt the reply from the footer. Common exact-only and machine-only
requests do.

The adapter is separate from the provider-neutral OPENCNTX runtime. It does not
install or trust itself, change `opencntx` commands, save project state, or
control Codex chrome or third-party interfaces. It is an optional Codex
integration, not a model-independent guarantee that every provider will render
the card.

## Install locally

Copy the hook and both skill directories from `integrations/codex/` into your
Codex Home. Keep the hook at `hooks/opencntx_footer.py` and the skills at
`skills/opencntx-footer/` and `skills/opencntx-visual-artist/`. Merge this
example into the existing `hooks.json`, preserving any other configured hooks.
Replace `<CODEX_HOME>` with the user's Codex Home path before enabling it.

```json
{
  "hooks": {
    "UserPromptSubmit": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"<CODEX_HOME>/hooks/opencntx_footer.py\" submit",
            "commandWindows": "py -3 \"<CODEX_HOME>\\hooks\\opencntx_footer.py\" submit",
            "statusMessage": "Applying OPENCNTX presentation guidance",
            "timeout": 3,
            "additionalContextLimit": 800
          }
        ]
      }
    ]
  }
}
```

For Windows, `commandWindows` uses `py -3`. If Python uses another command or
Codex Home is customized, adjust that command and path. Review and trust the
changed hook definition in Codex's `/hooks` view or Desktop hook settings
before relying on it. Do not register an OPENCNTX `Stop` hook.

## Behavior

- Normal prose gets one compact continuation-card instruction in the response
  language. The assistant is asked to use existing task, roadmap, and evidence
  files and link only to sources that exist. It should not invent an assignment
  or make a note solely to supply a link.
- `Model` comes from the current hook payload when available. `Chat` is the
  transcript file size at prompt submission. `Tokens` comes only from the
  newest recognized `token_count` record in the supplied transcript. No token
  estimate or other-session fallback is used.
- The hook context is kept short. It activates the Visual Artist skill only
  when a design or review action is close to a human-facing target. Common
  exact-only and machine-only phrase checks cover English, Dutch, French, and
  German, without claiming complete language coverage.
- Codex may still produce an incomplete card. The adapter does not start a
  second assistant turn to repair it.
- Human-facing design work pairs the Visual Artist design pass with a bounded
  consistency, completeness, determinism, and scope review. Automated checks
  are not human visual review.

## Verify

From the OPENCNTX repository, run:

```sh
PYTHONPATH=src python -m unittest tests.test_codex_presentation_adapter tests.test_presentation -v
python -m py_compile integrations/codex/hooks/opencntx_footer.py
python tools/render_visual_tokens.py --check
python tools/visual_quality_gate.py
python -m unittest tests.test_visual_design tests.test_visual_site -v
```

Then run `codex --strict-config doctor --summary` and test one ordinary prose
prompt, one explicit JSON-only prompt, and one visual-design prompt in a fresh
Codex session. Verify that the ordinary response uses current
`UserPromptSubmit` values and that no OPENCNTX `Stop` hook is registered.
Automated checks verify adapter behavior and visual-system contracts. Inspect
a rendered surface separately before claiming human visual acceptance.
