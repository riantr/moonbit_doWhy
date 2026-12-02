#!/usr/bin/env python3
"""Check that the README and the module manifest agree on the version.

The README is what the registry shows to a user, and the version badge in it
is a link that points at a specific release. If the badge names a version the
manifest does not have, the page advertises a release that does not exist.

The check therefore does two things:

1. it reads the version out of ``moon.mod``,
2. it scans the README for every version-looking token and requires all of
   them to be that version.

It exits 1 and prints the offending lines when they disagree.

The README names the version of the toolchain it is written against and the
version of the upstream it is a port of, and those are not releases of this
package. So the check requires two things: the badge of the registry names the
version of the manifest, and every version of the family of the manifest that
the README names is the version of the manifest.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "moon.mod"
README = ROOT / "README.mbt.md"

VERSION_PATTERN = re.compile(r"v(\d+\.\d+\.\d+)")


def manifest_version() -> str:
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("version"):
            _, _, value = stripped.partition("=")
            return value.strip().strip('"')
    raise SystemExit(f"no version field in {MANIFEST}")


def readme_versions(text: str) -> list[tuple[int, str, str]]:
    """Every version-looking token in the README, with its line number."""
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        for match in VERSION_PATTERN.finditer(line):
            found.append((number, match.group(0), match.group(1)))
    return found


def family(version: str) -> str:
    """The family of a version: its major and its minor part.

    The README names the version of the toolchain it is written against and
    the version of the upstream it is a port of, and those are not releases
    of this package. A release of this package is a version of the family of
    the manifest, and every one of them has to be the version of the
    manifest.
    """
    parts = version.split(".")
    if len(parts) < 2:
        return version
    return ".".join(parts[:2])


def main() -> int:
    version = manifest_version()
    text = README.read_text(encoding="utf-8")
    mentions = readme_versions(text)

    if not mentions:
        print(f"README does not mention any version; expected v{version}.")
        return 1

    # The badge is the link that points at the release of the registry, so it
    # has to name the version of the manifest whatever the rest of the
    # document says.
    badge = [item for item in mentions if "mooncakes.io/assets/badge" in text.splitlines()[item[0] - 1]]
    if not badge:
        print("README holds no badge of the registry; the version is not linked.")
        return 1
    for number, token, found in badge:
        if found != version:
            print(f"README.mbt.md:{number}: the badge names {token}, expected v{version}")
            return 1

    stale = [item for item in mentions if family(item[2]) == family(version) and item[2] != version]
    if stale:
        print(f"moon.mod is at {version}, the README disagrees:")
        for number, token, found in stale:
            print(f"  README.mbt.md:{number}: {token} (expected v{version})")
        return 1

    print(f"moon.mod and README.mbt.md agree on v{version}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
