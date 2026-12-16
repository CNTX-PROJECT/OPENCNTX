#!/usr/bin/env python3
"""Local Codex continuation-card and Visual Artist adapter."""

from __future__ import annotations

import json
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any

SKIP_PATTERNS = (
    r"\b(?:respond|reply|answer|return|output|print)\s+(?:with\s+)?only\b",
    r"\b(?:only|exactly)\s+(?:the following|this|one word|one line|a single line|json|csv|code)\b",
    r"\bno\s+(?:extra|additional)\s+(?:text|commentary|explanation|footer)\b",
    r"\bdo not (?:add|include) (?:a |the )?footer\b",
    r"\b(?:without|omit|skip|exclude|remove|leave out)\s+(?:(?:any|the)\s+)?(?:Model/Voorstel[\s-]+)?footer\b",
    r"\bno\s+(?:(?:Model/Voorstel)[\s-]+)?footer\b",
    r"\b(?:geen|zonder)\s+(?:(?:Model/Voorstel)[\s-]+)?footer\b",
    r"\b(?:laat|sla|verwijder)\s+(?:de\s+)?footer\s+(?:weg|over)\b",
    r"\b(?:geef|antwoord|schrijf|toon|retourneer)\s+alleen\b",
    r"\b(?:enkel|uitsluitend)\s+(?:deze|dit|json|csv|code|de letterlijke tekst)\b",
    r"\b(?:only|just|exactly)\s+(?:(?:a|the|one|a single|one short)\s+)?(?:markdown\s+)?(?:table|sentence|paragraph|line)\b",
    r"\b(?:table|sentence|paragraph)\s+only\b",
    r"\b(?:alleen|enkel|uitsluitend)\s+(?:een\s+|de\s+)?(?:tabel|zin|alinea|regel)\b",
    r"\bgeen\s+(?:extra|aanvullende)\s+(?:tekst|uitleg|footer)\b",
    r"\bvoeg\s+geen\s+(?:footer|extra\s+tekst)\s+toe\b",
    r"\b(?:exactly|verbatim|literally)\s+(?:the\s+)?(?:following|text|phrase|string|response|output|quote)\b",
    r"\b(?:exact|letterlijk)\s+(?:de\s+)?(?:volgende\s+)?(?:tekst|zin|frase|string|uitvoer|antwoord)\b",
    r"\b(?:réponds|répondez|répondre|retourne|retourner|fournis|fournir|écris|ecris)\s+uniquement\b",
    r"\buniquement\s+(?:ce|cette|ces|du|de la|de l')\s*(?:json|csv|code|texte|phrase|ligne|tableau|réponse)\b",
    r"\b(?:sans|pas de)\s+(?:texte|commentaire|explication|footer)\s*(?:supplémentaire)?\b",
    r"\b(?:antworte|antworten|gib|liefere|schreibe|schreib)\s+(?:mir\s+)?nur\b",
    r"\bnur\s+(?:dieses|diesen|diese|das|die|den|eine|einen|ein)?\s*(?:json|csv|code|text|satz|zeile|tabelle|antwort)\b",
    r"\b(?:keinen|keine|kein)\s+(?:zusätzlichen\s+)?(?:text|kommentar|erklärung|footer)\b",
    r"\bohne\s+(?:zusätzlichen\s+)?(?:text|kommentar|erklärung|footer)\b",
)
MACHINE_OUTPUT_PATTERNS = (
    (
        r"\b(?:return|respond|answer|output|emit|provide|generate|give\s+me)\s+"
        r"(?:a\s+|an\s+)?(?:valid\s+|raw\s+|compact\s+|pretty[- ]printed\s+)?"
        r"(?:json|csv|yaml|xml)\b"
    ),
    r"\b(?:as|in)\s+(?:valid\s+|raw\s+)?(?:json|csv|yaml|xml)\b",
)
VISUAL_ACTION_RE = re.compile(
    r"\b(?:design|redesign|style|restyle|layout|polish|improve|review|audit|"
    r"create|build|update|edit|change|modify|refine|render|generate|integrate|"
    r"visuali[sz]e|illustrate|ontwerp|herontwerp|vormgeef|maak|verbeter|"
    r"beoordeel|herzie|integreer\w*|integreren|pas|aanpas\w*|uitbreiden|améliore|"
    r"concevoir|créer|crée|réviser|intégrer|gestalten|entwerfen|überarbeiten|"
    r"integrieren)\b",
    re.IGNORECASE,
)
VISUAL_TARGET_RE = re.compile(
    r"\b(?:visual(?:s|ization|isation)?|visueel|visuele|interface|ui|ux|website|"
    r"webpage|web\s+page|dashboard|markdown\s+(?:guide|document|page)|readme|"
    r"layout|typography|"
    r"typografie|accessibility|toegankelijkheid|obsidian(?:\s+(?:note|page|view))?|"
    r"styled\s+(?:note|document|page)|stylesheet|css|design\s+system|presentation|"
    r"presentatie|human-facing\s+(?:interface|page|document)|user-facing\s+(?:interface|page|document)|"
    r"readability|scanability|hierarchy|spacing|contrast|diagram|chart|poster|"
    r"graphic|illustration|icon|logo|slide(?:\s+deck)?|infographic|visual\s+artist)\b",
    re.IGNORECASE,
)

TOKEN_EVENT_RE = re.compile(rb'"type"\s*:\s*"token_count"')
MAX_TOKEN_TRANSCRIPT_BYTES = 128 * 1024 * 1024
MAX_TOKEN_EVENT_BYTES = 64 * 1024
TOKEN_SCAN_CHUNK_BYTES = 65_536
REVERSED_TOKEN_EVENT_RE = re.compile(rb'"tnuoc_nekot"\s{0,256}:\s{0,256}"epyt"')
REVERSED_TOKEN_MARKER_SPAN = 13 + 256 + 1 + 256 + 6


class _ReverseTokenMarker:
    """Find the bounded reverse spelling of a token event across chunks."""

    def __init__(self) -> None:
        self.tail = b""
        self.found = False

    def feed_earlier(self, fragment: bytes) -> None:
        if self.found or not fragment:
            return
        candidate = self.tail + fragment[::-1]
        if REVERSED_TOKEN_EVENT_RE.search(candidate) is not None:
            self.found = True
            return
        self.tail = candidate[-(REVERSED_TOKEN_MARKER_SPAN - 1) :]


class _PendingTranscriptLine:
    """Keep small records intact and scan overlong records with bounded state."""

    def __init__(self) -> None:
        self.content: bytes | None = b""
        self.marker: _ReverseTokenMarker | None = None
        self.size = 0

    def prepend(self, earlier: bytes) -> None:
        if not earlier:
            return
        new_size = self.size + len(earlier)
        if self.marker is not None:
            self.marker.feed_earlier(earlier)
        elif new_size <= MAX_TOKEN_EVENT_BYTES:
            assert self.content is not None
            self.content = earlier + self.content
        else:
            assert self.content is not None
            marker = _ReverseTokenMarker()
            marker.feed_earlier(self.content)
            marker.feed_earlier(earlier)
            self.content = None
            self.marker = marker
        self.size = new_size

    def event(self) -> tuple[bool, int | None]:
        if self.marker is not None:
            return self.marker.found, None
        if not self.content:
            return False, None
        return _token_event_total(self.content)


def _transcript_size(data: dict[str, Any]) -> str:
    """Measure only the supplied transcript file's size; never read its content."""
    raw_path = data.get("transcript_path")
    if not isinstance(raw_path, str) or not raw_path.strip():
        return "not measured"
    try:
        path = Path(raw_path)
        details = path.lstat()
        if not stat.S_ISREG(details.st_mode):
            return "not measured"
        megabytes = details.st_size / 1_000_000
        return f"{megabytes:.1f}".replace(".", ",") + " MB"
    except (OSError, ValueError):
        return "not measured"


def _token_total_from_payload(payload: object) -> int | None:
    if not isinstance(payload, dict):
        return None
    info = payload.get("info")
    usage = info.get("total_token_usage") if isinstance(info, dict) else None
    total = usage.get("total_tokens") if isinstance(usage, dict) else None
    if isinstance(total, bool) or not isinstance(total, int) or total < 0:
        return None
    return total


def _transcript_token_total(data: dict[str, Any]) -> int | None:
    """Read the newest recognized token event without scanning old transcript text."""
    session = data.get("session_id")
    turn = data.get("turn_id")
    raw_path = data.get("transcript_path")
    if (
        not isinstance(session, str)
        or not session.strip()
        or not isinstance(turn, str)
        or not turn.strip()
        or not isinstance(raw_path, str)
        or not raw_path.strip()
    ):
        return None
    try:
        path = Path(raw_path)
        before = path.lstat()
        if not stat.S_ISREG(before.st_mode) or before.st_size > MAX_TOKEN_TRANSCRIPT_BYTES:
            return None
        descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        with os.fdopen(descriptor, "rb") as stream:
            opened = os.fstat(stream.fileno())
            if (
                not stat.S_ISREG(opened.st_mode)
                or (opened.st_dev, opened.st_ino) != (before.st_dev, before.st_ino)
                or opened.st_size > MAX_TOKEN_TRANSCRIPT_BYTES
            ):
                return None
            pending = _PendingTranscriptLine()
            first_chunk = True
            position = opened.st_size
            while position > 0:
                start = max(0, position - TOKEN_SCAN_CHUNK_BYTES)
                stream.seek(start)
                chunk = stream.read(position - start)
                parts = chunk.split(b"\n")
                if first_chunk:
                    first_chunk = False
                    if len(parts) == 1:
                        pending.prepend(parts[0])
                    else:
                        found_event, total = _token_event_total(parts[-1])
                        if found_event:
                            return total
                        for raw_line in reversed(parts[1:-1]):
                            found_event, total = _token_event_total(raw_line)
                            if found_event:
                                return total
                        pending.prepend(parts[0])
                elif len(parts) == 1:
                    pending.prepend(chunk)
                else:
                    pending.prepend(parts[-1])
                    found_event, total = pending.event()
                    if found_event:
                        return total
                    pending = _PendingTranscriptLine()
                    for raw_line in reversed(parts[1:-1]):
                        found_event, total = _token_event_total(raw_line)
                        if found_event:
                            return total
                    pending.prepend(parts[0])
                if start == 0:
                    found_event, total = pending.event()
                    return total if found_event else None
                position = start
            found_event, total = pending.event()
            return total if found_event else None
    except (OSError, ValueError, TypeError):
        return None


def _format_token_total(value: int | None) -> str:
    if value is None:
        return "not measured"
    if value >= 1_000_000:
        return f"≈{value / 1_000_000:.1f}".replace(".", ",") + "M"
    if value >= 1_000:
        return f"≈{value / 1_000:.1f}".replace(".", ",") + "k"
    return str(value)


def _token_event_total(raw_line: bytes) -> tuple[bool, int | None]:
    if TOKEN_EVENT_RE.search(raw_line) is None:
        return False, None
    if len(raw_line) > MAX_TOKEN_EVENT_BYTES:
        return True, None
    try:
        record = json.loads(raw_line)
    except (UnicodeError, ValueError):
        return True, None
    if not isinstance(record, dict):
        return False, None
    if record.get("type") == "token_count":
        payload = record.get("payload")
    elif record.get("type") == "event_msg":
        payload = record.get("payload")
        if not isinstance(payload, dict) or payload.get("type") != "token_count":
            return False, None
    else:
        return False, None
    return True, _token_total_from_payload(payload)


def _footer_skill_context(model: str, chat: str, tokens: str) -> str:
    return (
        "Apply `$opencntx-footer`. For normal prose, finish with one compact "
        "continuity card in the reply language. Include localized labels for "
        "Assignment, Status, Now, Then, Chat, Tokens, Model and Proposal. "
        "Link only to existing task, roadmap or evidence "
        "files. Keep exact-output and machine-only requests unchanged.\n\n"
        "Trusted values for this turn: "
        f"Model `{model}`; Chat `{chat}`; Tokens `{tokens}`. Copy measured "
        "values exactly. Translate unavailable-value placeholders to the reply language. "
        "Chat is transcript file size at prompt submission. Tokens is the latest "
        "recognized same-session token_count total then, not necessarily including "
        "this answer. It is not account usage or remaining capacity. Never estimate "
        "tokens; translate the unavailable-value text to the reply language."
    )


def _emit(value: dict[str, Any] | None = None) -> None:
    if value is not None:
        sys.stdout.write(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n")


def _skip_requested(prompt: str) -> bool:
    return any(
        re.search(pattern, prompt, re.IGNORECASE)
        for pattern in (*SKIP_PATTERNS, *MACHINE_OUTPUT_PATTERNS)
    )


def _visual_work_requested(prompt: str) -> bool:
    actions = [match.span() for match in VISUAL_ACTION_RE.finditer(prompt)]
    targets = [match.span() for match in VISUAL_TARGET_RE.finditer(prompt)]
    return any(abs(action[0] - target[0]) <= 180 for action in actions for target in targets)


def _visual_skill_context() -> str:
    """Provide only the brief trigger instruction; the installed skill carries detail."""
    return (
        "Activate `$opencntx-visual-artist` and pair the design pass with "
        "`BOUNDED_PERFECTION`. Check hierarchy, accessibility, responsive use, "
        "consistency, completeness and scope. Inspect a rendered result when "
        "available. Automated checks are not human visual review. Do not claim "
        "control of Codex chrome or another application's interface."
    )


def submit(data: dict[str, Any]) -> None:
    prompt = data.get("prompt", "")
    if not isinstance(prompt, str):
        prompt = ""
    skip_footer = _skip_requested(prompt)
    model = data.get("model")
    if not isinstance(model, str) or not model.strip():
        model = "not reliably available"
    chat = _transcript_size(data)
    token_total = _transcript_token_total(data) if not skip_footer else None
    tokens = _format_token_total(token_total)

    contexts: list[str] = []
    if not skip_footer:
        contexts.append(
            _footer_skill_context(model, chat, tokens)
            + "\n\nBefore writing the card, use the active workspace and conversation: "
            "read project instructions and the current task/roadmap/handoff sources "
            "that actually exist. Use Markdown links to relevant existing files so "
            "the next turn can reopen the assignment, roadmap, or evidence. Do not "
            "invent a tracked assignment or create a note just to make a link. "
            "When there is no durable task record, say the assignment comes from "
            "this conversation and link to the most relevant existing project source "
            "only if one exists."
        )
    if _visual_work_requested(prompt):
        contexts.append(_visual_skill_context())
    if not contexts:
        return
    extra = "\n\n".join(contexts)
    _emit(
        {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": extra,
            }
        }
    )


def main() -> int:
    try:
        event = sys.argv[1] if len(sys.argv) > 1 else ""
        data = json.load(sys.stdin)
        if not isinstance(data, dict):
            return 0
        if event == "submit":
            submit(data)
        elif event == "stop":
            # Safe no-op for stale hook registrations. OPENCNTX does not
            # continue or rewrite a completed assistant turn.
            return 0
    except (OSError, UnicodeError, ValueError, TypeError):
        # Fail open: a presentation helper must not break Codex work.
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
