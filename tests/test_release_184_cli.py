"""Fresh-process qualification of the new negotiated CLI routes."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from opencntx.knowledge import list_techniques, make_technique_card, save_technique
from tests.test_presentation import BINDING, envelope

ROOT = Path(__file__).resolve().parents[1]


def card(name: str = "Procedure") -> dict:
    return make_technique_card(
        technique_id="procedure",
        name=name,
        trigger="Test fixture",
        preconditions=[],
        steps=["Inspect"],
        tools=[],
        risks=[],
        outputs=[],
        source_digests=[],
    )


class Release184CliTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="ocx-184-cli-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def cli(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "-m", "opencntx", *arguments],
            cwd=self.root,
            env={**os.environ, "PYTHONPATH": str(ROOT / "src"), "PYTHONUTF8": "1"},
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
            check=False,
        )

    def test_footer_context_binding_suppression_and_duplicate_keys(self) -> None:
        path = self.root / "envelope.json"
        path.write_text(json.dumps(envelope()), encoding="utf-8")
        args = [
            "knowledge",
            "footer",
            "--from-host-envelope-v2",
            str(path),
            "--session-id",
            BINDING["session_id"],
            "--context-generation",
            BINDING["context_generation"],
            "--source-digest",
            BINDING["source_digest"],
        ]
        rendered = self.cli(*args)
        self.assertEqual(rendered.returncode, 0, rendered.stderr)
        self.assertIn("**Model:** unknown", rendered.stdout)
        machine = self.cli(*args, "--output-kind", "json")
        self.assertEqual((machine.returncode, machine.stdout), (0, ""))
        rejected = self.cli(*args, "--context-generation", "NEW-CONTEXT")
        self.assertNotEqual(rejected.returncode, 0)
        self.assertNotIn("Traceback", rejected.stderr)
        path.write_text('{"format":"duplicate",' + json.dumps(envelope())[1:], encoding="utf-8")
        rejected = self.cli(*args)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertNotIn("Traceback", rejected.stderr)

    def test_two_process_technique_updates_have_exactly_one_winner(self) -> None:
        initial = card()
        save_technique(self.root, initial)
        paths = []
        for number in range(2):
            path = self.root / f"update-{number}.json"
            path.write_text(json.dumps(card(name=f"Writer {number}")), encoding="utf-8")
            paths.append(path)

        def update(path: Path):
            return self.cli(
                "knowledge",
                "technique",
                "add",
                "--input",
                str(path),
                "--expected-digest",
                initial["card_digest"],
            )

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(update, paths))
        self.assertEqual(sum(result.returncode == 0 for result in results), 1)
        self.assertEqual(len(list_techniques(self.root)), 1)
        self.assertTrue(all("Traceback" not in result.stderr for result in results))

    def test_missing_visual_source_has_a_public_error_without_traceback(self) -> None:
        from tests.test_visual_design import intent

        path = self.root / "intent.json"
        path.write_text(json.dumps(intent()), encoding="utf-8")
        result = self.cli(
            "knowledge", "visual", "preview", "--document", "missing.md", "--intent", str(path)
        )
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
