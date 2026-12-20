"""Process-boundary tests for the optional local Codex presentation adapter."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / "integrations" / "codex" / "hooks" / "opencntx_footer.py"
HOOK_CONFIG = ROOT / "integrations" / "codex" / "hooks.json"


class CodexPresentationAdapterTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="ocx-codex-hook-")
        self.addCleanup(temporary.cleanup)
        self.codex_home = Path(temporary.name)
        self.workspace = self.codex_home / "workspace"
        (self.workspace / "docs").mkdir(parents=True)
        (self.workspace / "docs" / "roadmap.md").write_text("# Roadmap\n")
        self.transcript = self.codex_home / "rollout.jsonl"
        self.transcript.write_bytes(b"x" * 1_550_000)

        for skill_name in ("opencntx-footer", "opencntx-visual-artist"):
            skill = self.codex_home / "skills" / skill_name / "SKILL.md"
            skill.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(
                ROOT / "integrations" / "codex" / "skills" / skill_name / "SKILL.md",
                skill,
            )

    def hook(self, event: str, payload: dict[str, object]) -> str:
        result = subprocess.run(
            [sys.executable, str(HOOK), event],
            cwd=ROOT,
            env={**os.environ, "CODEX_HOME": str(self.codex_home)},
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        return result.stdout

    def context(self, payload: dict[str, object] | None = None) -> dict[str, object]:
        value: dict[str, object] = {
            "session_id": "session-test",
            "turn_id": "turn-test",
            "model": "gpt-6-luna",
            "cwd": str(self.workspace),
            "transcript_path": str(self.transcript),
            "prompt": "Continue the active project task.",
        }
        if payload:
            value.update(payload)
        return value

    def submit_context(self, payload: dict[str, object] | None = None) -> str:
        return self.hook("submit", self.context(payload))

    def test_prompt_submit_supplies_current_footer_values_and_visual_skill(self) -> None:
        value = json.loads(
            self.submit_context({"prompt": "Review a Markdown guide and improve its layout."})
        )
        specific = value["hookSpecificOutput"]
        self.assertEqual(specific["hookEventName"], "UserPromptSubmit")
        extra = specific["additionalContext"]
        for expected in (
            "Assignment",
            "Status",
            "Now",
            "Then",
            "Chat",
            "Tokens",
            "Model",
            "Proposal",
            "Model `gpt-6-luna`",
            "Chat `1,6 MB`",
            "Tokens `not measured`",
            "Never estimate tokens",
            "$opencntx-visual-artist",
            "BOUNDED_PERFECTION",
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, extra)
        self.assertNotIn("Stop-hook continuation", extra)
        self.assertLess(len(extra.encode("utf-8")), 2_500)
        self.assertFalse((self.codex_home / "tmp" / "opencntx-footer").exists())

    def test_brief_ordinary_prose_still_gets_footer_guidance(self) -> None:
        for index, prompt in enumerate(("Give a short normal reply.",)):
            with self.subTest(prompt=prompt):
                value = json.loads(
                    self.submit_context({"turn_id": f"brief-turn-{index}", "prompt": prompt})
                )
                extra = value["hookSpecificOutput"]["additionalContext"]
                self.assertIn("Assignment", extra)
                self.assertIn("Tokens `not measured`", extra)

    def test_prompt_submit_uses_latest_recognized_token_telemetry(self) -> None:
        rows = [
            {
                "type": "event_msg",
                "payload": {
                    "type": "user_message",
                    "text": "MESSAGE_CANARY total_tokens 9000000",
                },
            },
            {
                "type": "event_msg",
                "payload": {
                    "type": "token_count",
                    "info": {"total_token_usage": {"total_tokens": 12_000_000}},
                },
            },
            {
                "type": "event_msg",
                "payload": {
                    "type": "token_count",
                    "info": {"total_token_usage": {"total_tokens": 12_345_678}},
                },
            },
        ]
        self.transcript.write_text(
            "".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8"
        )
        extra = json.loads(self.submit_context())["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Tokens `≈12,3M`", extra)
        self.assertNotIn("MESSAGE_CANARY", extra)

    def test_latest_token_telemetry_is_found_near_the_end_of_a_large_transcript(self) -> None:
        padding = (json.dumps({"type": "message", "text": "unrelated"}) + "\n") * 40_000
        event = {
            "type": "event_msg",
            "payload": {
                "type": "token_count",
                "info": {"total_token_usage": {"total_tokens": 5678}},
            },
        }
        self.transcript.write_text(padding + json.dumps(event) + "\n", encoding="utf-8")
        extra = json.loads(self.submit_context())["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Tokens `≈5,7k`", extra)

    def test_oversized_non_token_line_is_skipped_with_bounded_memory(self) -> None:
        event = {
            "type": "event_msg",
            "payload": {
                "type": "token_count",
                "info": {"total_token_usage": {"total_tokens": 4321}},
            },
        }
        large_message = {"type": "message", "text": "x" * (16 * 1024 * 1024)}
        self.transcript.write_text(
            json.dumps(event) + "\n" + json.dumps(large_message) + "\n",
            encoding="utf-8",
        )
        extra = json.loads(self.submit_context())["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Tokens `≈4,3k`", extra)

    def test_unknown_or_malformed_token_telemetry_stays_unmeasured(self) -> None:
        unknown = {"type": "message", "text": "total_tokens 9000000"}
        self.transcript.write_text(json.dumps(unknown) + "\n", encoding="utf-8")
        extra = json.loads(self.submit_context())["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Tokens `not measured`", extra)

        malformed = {
            "type": "event_msg",
            "payload": {
                "type": "token_count",
                "info": {"total_token_usage": {"total_tokens": "invalid"}},
            },
        }
        self.transcript.write_text(json.dumps(malformed) + "\n", encoding="utf-8")
        extra = json.loads(self.submit_context({"turn_id": "turn-malformed"}))[
            "hookSpecificOutput"
        ]["additionalContext"]
        self.assertIn("Tokens `not measured`", extra)

        oversized = json.dumps(malformed) + (" " * (64 * 1024)) + "\n"
        self.transcript.write_text(oversized, encoding="utf-8")
        extra = json.loads(self.submit_context({"turn_id": "turn-oversized"}))[
            "hookSpecificOutput"
        ]["additionalContext"]
        self.assertIn("Tokens `not measured`", extra)

    def test_transcript_measurement_and_model_fallback_are_explicit(self) -> None:
        extra = json.loads(self.submit_context({"model": "", "prompt": "Explain this task."}))[
            "hookSpecificOutput"
        ]["additionalContext"]
        self.assertIn("Model `not reliably available`", extra)
        self.assertIn("Chat `1,6 MB`", extra)

        link = self.codex_home / "transcript-link"
        link.symlink_to(self.transcript)
        extra = json.loads(
            self.submit_context({"turn_id": "turn-symlink", "transcript_path": str(link)})
        )["hookSpecificOutput"]["additionalContext"]
        self.assertIn("Chat `not measured`", extra)

    def test_exact_only_and_machine_prompts_get_no_footer_context(self) -> None:
        prompts = (
            "Return only JSON with one key named ok.",
            "Return a valid JSON object with one key named ok.",
            "Write exactly this phrase: ready.",
            "Geef geen Model/Voorstel-footer.",
            "Réponds uniquement en JSON.",
            "Antworte nur mit einer JSON-Zeile.",
            "Gib mir nur den Code.",
        )
        for number, prompt in enumerate(prompts):
            with self.subTest(prompt=prompt):
                self.assertEqual(
                    self.submit_context({"turn_id": f"turn-exact-{number}", "prompt": prompt}),
                    "",
                )

    def test_visual_skill_is_triggered_by_design_work_not_a_markdown_mention(self) -> None:
        ordinary = json.loads(
            self.submit_context({"prompt": "What is Markdown and when should I use it?"})
        )["hookSpecificOutput"]["additionalContext"]
        self.assertNotIn("$opencntx-visual-artist", ordinary)
        design = json.loads(
            self.submit_context(
                {"turn_id": "visual-design", "prompt": "Improve the Obsidian note layout."}
            )
        )["hookSpecificOutput"]["additionalContext"]
        self.assertIn("$opencntx-visual-artist", design)
        localized_design = json.loads(
            self.submit_context(
                {
                    "turn_id": "localized-visual-design",
                    "prompt": "Integreer de visuele uitbreiding in de Obsidian-notitie.",
                }
            )
        )["hookSpecificOutput"]["additionalContext"]
        self.assertIn("$opencntx-visual-artist", localized_design)

    def test_stop_event_is_a_noop_and_cannot_start_a_second_answer(self) -> None:
        output = self.hook(
            "stop",
            self.context(
                {
                    "last_assistant_message": "An answer with a deliberately bad footer.",
                    "stop_hook_active": False,
                }
            ),
        )
        self.assertEqual(output, "")

    def test_install_config_registers_only_prompt_submit_for_opencntx(self) -> None:
        config = json.loads(HOOK_CONFIG.read_text(encoding="utf-8"))
        self.assertIn("Optional always-on", config["description"])
        self.assertEqual(set(config["hooks"]), {"UserPromptSubmit"})
        command = config["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        self.assertTrue(command.endswith('opencntx_footer.py" submit'))
        command_windows = config["hooks"]["UserPromptSubmit"][0]["hooks"][0]["commandWindows"]
        self.assertIn("<CODEX_HOME>\\hooks\\opencntx_footer.py", command_windows)
        self.assertEqual(
            config["hooks"]["UserPromptSubmit"][0]["hooks"][0]["additionalContextLimit"], 800
        )
        self.assertNotIn("opencntx_footer.py stop", HOOK_CONFIG.read_text())
        self.assertIn("<CODEX_HOME>", command_windows)

    def test_footer_skill_is_on_demand_by_default(self) -> None:
        skill_path = ROOT / "integrations" / "codex" / "skills" / "opencntx-footer" / "SKILL.md"
        skill = " ".join(skill_path.read_text(encoding="utf-8").split())
        self.assertIn("explicitly asks", skill)
        self.assertIn("Do not add it to ordinary responses by default", skill)
        self.assertNotIn("End normal prose with", skill)


if __name__ == "__main__":
    unittest.main()
