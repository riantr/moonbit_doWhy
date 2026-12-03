"""The sentences of the README and the coverage of the audit.

The audit of the document ties every claim of the README to the source of the
upstream and to the tree of the port.  A sentence that no claim names and that
holds no number of the checker of the counts is a sentence that no check holds:
nothing goes red when the upstream or the tree moves away from it, and the
sentence drifts.

This module measures that blind spot.  It splits the document into sentences,
it counts the sentences that a claim of the audit names, the sentences that a
number of the checker of the counts binds and the sentences that are bound by
neither.  The count of the last kind is the blind spot, and it is a number of
the repository: the checker of the published counts binds the number that the
README publishes to the measurement of this module, so the blind spot cannot
grow without a number of the document that says so.

The splitting of the document is the one of the review that read the sentences
the machinery of the repository does not look at.  The document is wrapped, so
the paragraphs are joined before they are cut, and the fences of the code and
the rows of the tables are not sentences of the document.

Usage:
    python _verify/readme_sentences.py
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import audit_readme as ar  # noqa: E402
import check_number_coverage as cnc  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
README = ROOT / "README.mbt.md"
ARTEFACT = HERE / "readme_sentences.json"

CODE = re.compile(r"```.*?```", re.DOTALL)
HEADING = re.compile(r"^\s*(#{1,6})\s+(.*)$")
TABLE = re.compile(r"^\s*\|")
BULLET = re.compile(r"^\s*([-*+]|\d+\.)\s")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
END = re.compile(r"(?<=[.!?])\s+(?=[A-Z`\"'(])")


def needles_of_the_claims() -> list[str]:
    """The texts of the README that a claim of the audit names."""
    out = []
    for _section, line, _statement, _checks in ar.CLAIMS:
        if line.startswith("@"):
            out.append(line[1:])
    return out


def readme_text() -> str:
    """The text of the README of the repository."""
    return README.read_text(encoding="utf-8")


def blocks_of_the_readme(text: str) -> list[tuple[str, list[str]]]:
    """The paragraphs of the README with the heading they belong to."""
    without_code = CODE.sub("", text)
    blocks: list[tuple[str, list[str]]] = []
    section = "the document"
    current: list[str] = []
    for line in without_code.split("\n"):
        heading = HEADING.match(line)
        if heading:
            if current:
                blocks.append((section, current))
                current = []
            section = heading.group(2).strip()
            continue
        if TABLE.match(line):
            if current:
                blocks.append((section, current))
                current = []
            continue
        if not line.strip():
            if current:
                blocks.append((section, current))
                current = []
            continue
        if BULLET.match(line) and current:
            blocks.append((section, current))
            current = []
        current.append(line.strip())
    if current:
        blocks.append((section, current))
    return blocks


def sentences(text: str) -> list[tuple[str, str]]:
    """The sentences of the README with the section they belong to."""
    found: list[tuple[str, str]] = []
    for section, lines in blocks_of_the_readme(text):
        text = LINK.sub(r"\1", " ".join(lines))
        for sentence in END.split(text):
            sentence = sentence.strip()
            if not sentence or not re.search(r"[a-zA-Z]{3}", sentence):
                continue
            found.append((section, sentence))
    return found


def covered_by_a_claim(sentence: str, needles: list[str]) -> bool:
    """The claim of the audit that names the sentence."""
    flat = " ".join(sentence.split())
    for needle in needles:
        if " ".join(needle.split()) in flat:
            return True
    return False


def holds_a_number(sentence: str) -> bool:
    """The sentence holds a number the checker of the counts has to bind."""
    flat = " ".join(sentence.split())
    if cnc.TOKEN.search(flat):
        return True
    return cnc.SPELLED_TOKEN.search(flat) is not None


def coverage(text: str | None = None) -> dict[str, int]:
    """The coverage of the sentences of the README."""
    if text is None:
        text = readme_text()
    needles = needles_of_the_claims()
    total = 0
    named = 0
    numbered = 0
    neither = 0
    for _section, sentence in sentences(text):
        total += 1
        if covered_by_a_claim(sentence, needles):
            named += 1
            continue
        if holds_a_number(sentence):
            numbered += 1
            continue
        neither += 1
    return {
        "sentences": total,
        "named_by_a_claim": named,
        "bound_by_a_number": numbered,
        "bound_by_neither": neither,
        "claims_of_the_audit": len(ar.CLAIMS),
    }


def write_artefact(measured: dict[str, int]) -> None:
    """The measurement of the coverage, as the artefact of the repository."""
    ARTEFACT.write_text(
        json.dumps(measured, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
    )
