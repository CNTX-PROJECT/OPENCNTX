"""Fail-closed regressions for directory enumeration errors."""

from __future__ import annotations

import errno
import stat
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from opencntx.knowledge import (
    KnowledgeError,
    build_adoption_manifest,
    write_adoption_manifest,
)


def fail_walk(top: str | bytes | Path, **kwargs: object):
    onerror = kwargs.get("onerror")
    if not callable(onerror):
        raise TypeError("directory walk must provide an onerror handler")
    failed = Path(top) / "unreadable"
    onerror(PermissionError(errno.EACCES, "permission denied", str(failed)))
    yield from ()


class WalkErrorRegressions(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory(prefix="ocx-walk-errors-")
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        (self.root / "README.md").write_text("# Source\n", encoding="utf-8")

    def test_reparse_point_entries_are_pruned_and_reported(self) -> None:
        link = self.root / "junction"
        link.mkdir()
        (link / "hidden.md").write_text("# Must stay outside scope\n", encoding="utf-8")

        def real_reparse_check(path: Path) -> bool:
            if path == link:
                return True
            from opencntx.knowledge_io import is_link_or_reparse

            return is_link_or_reparse(path)

        with patch("opencntx.knowledge.is_link_or_reparse", side_effect=real_reparse_check):
            adoption = build_adoption_manifest(self.root)
        self.assertIn("LINK_PRESENT", {finding["code"] for finding in adoption["audit"]["findings"]})

    def test_reparse_helper_uses_windows_file_attributes(self) -> None:
        from opencntx.knowledge_io import is_link_or_reparse

        path = self.root / "junction"
        fake_info = SimpleNamespace(st_mode=stat.S_IFDIR, st_file_attributes=0x0400)
        with patch.object(Path, "lstat", return_value=fake_info):
            self.assertTrue(is_link_or_reparse(path))

    def test_adoption_preview_and_manifest_write_fail_closed(self) -> None:
        preview = build_adoption_manifest(self.root)
        previous = write_adoption_manifest(
            self.root, expected_manifest_digest=preview["manifest_digest"]
        )
        destination = self.root / ".opencntx" / "adoption-v1.json"
        before = destination.read_bytes()

        with patch("opencntx.knowledge.os.walk", side_effect=fail_walk):
            with self.assertRaisesRegex(KnowledgeError, "Source enumeration failed"):
                build_adoption_manifest(self.root)
            with self.assertRaisesRegex(KnowledgeError, "Source enumeration failed"):
                write_adoption_manifest(
                    self.root,
                    expected_manifest_digest=previous["manifest_digest"],
                )

        self.assertEqual(destination.read_bytes(), before)

if __name__ == "__main__":
    unittest.main()
