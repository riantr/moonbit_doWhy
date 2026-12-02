#!/usr/bin/env python3
"""Check that the README and the module manifest agree.

The README is what the registry shows to a user, and the version badge in it
is a link that points at a specific release. If the badge names a version the
manifest does not have, the page advertises a release that does not exist.

The check therefore does four things:

1. it reads the version out of ``moon.mod``,
2. it scans the README for every version-looking token and requires all of
   them to be that version,
3. it requires the badge of the registry to name that version,
4. it requires the description of the manifest to agree with the README: the
   version of the upstream the package is a port of, and the claim that the
   package has no runtime dependency.

It reports every disagreement it finds and not only the first one. The checks
of the description do not depend on the versions of the document, so a README
that names no version at all is reported as a document that names no version
*and* a description that disagrees with it.

The description is the summary of the package on the page of the registry,
and the list of the features is the Status table of the README. A description
that holds the list as well is a second copy of that table, and a second
copy is a thing that drifts: the table is audited and the description is
not, so the description goes stale without a warning. The description
therefore has to stay a summary.

It exits 1 and prints the offending lines when they disagree.

The README names the version of the toolchain it is written against and the
version of the upstream it is a port of, and those are not releases of this
package. So the check requires two things: the badge of the registry names the
version of the manifest, and every version of the family of the manifest that
the README names is the version of the manifest.

The argument ``--falsify`` proves that the check fails when the two
disagree: every check is run against a tree that disagrees, one at a time,
and the check has to report the message of the defect every time. A tree that
reports another defect is not a proof, so every case names the message it
expects. Nothing of the repository is touched.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "moon.mod"
README = ROOT / "README.mbt.md"

VERSION_PATTERN = re.compile(r"v(\d+\.\d+\.\d+)")
UPSTREAM_PATTERN = re.compile(r"DoWhy (\d+\.\d+)")

# The claim about the runtime dependency, which the two documents have to
# make together or not at all.
DEPENDENCY_CLAIM = "zero external runtime dependencies"

# The description is a summary of the package, and the Status table of the
# README is the list of its features. The summary has to stay shorter than
# this, so that it cannot become a second copy of the list.
DESCRIPTION_LIMIT = 600


def manifest_text() -> str:
    """The text of the manifest."""
    return MANIFEST.read_text(encoding="utf-8")


def readme_text() -> str:
    """The text of the README."""
    return README.read_text(encoding="utf-8")


def manifest_version(manifest: str) -> str:
    """The version of the manifest."""
    for line in manifest.splitlines():
        stripped = line.strip()
        if stripped.startswith("version"):
            _, _, value = stripped.partition("=")
            return value.strip().strip('"')
    raise SystemExit(f"no version field in {MANIFEST}")


def manifest_description(manifest: str) -> str:
    """The description of the manifest."""
    match = re.search(r'^description = "(.*)"\s*$', manifest, re.MULTILINE)
    if match is None:
        raise SystemExit(f"no description field in {MANIFEST}")
    return match.group(1)


def readme_versions(text: str) -> list[tuple[int, str, str]]:
    """Every version-looking token in the README, with its line number."""
    found = []
    for number, line in enumerate(text.splitlines(), start=1):
        for match in VERSION_PATTERN.finditer(line):
            found.append((number, match.group(0), match.group(1)))
    return found


def upstream_version(text: str) -> str | None:
    """The version of the upstream a text names."""
    match = UPSTREAM_PATTERN.search(text)
    return match.group(1) if match else None


def family(version: str) -> str:
    """The family of a version: its major and its minor part.

    The README names the version of the toolchain it is written against and
    the version of the upstream it is a port of, and those are not releases of
    this package. A release of this package is a version of the family of the
    manifest, and every one of them has to be the version of the manifest.
    """
    parts = version.split(".")
    if len(parts) < 2:
        return version
    return ".".join(parts[:2])


def problems(manifest: str, readme: str) -> list[str]:
    """Every way in which the manifest and the README can disagree."""
    found: list[str] = []
    version = manifest_version(manifest)
    mentions = readme_versions(readme)

    if not mentions:
        found.append(f"the README does not mention any version; expected v{version}.")

    lines = readme.splitlines()

    # The badge is the link that points at the release of the registry, so it
    # has to name the version of the manifest whatever the rest of the
    # document says. A document that holds no badge at all and a document
    # whose badge names no version are two different defects, and the script
    # has to tell them apart.
    badge_lines = [
        number for number, line in enumerate(lines, start=1) if "mooncakes.io/assets/badge" in line
    ]
    badge = [item for item in mentions if item[0] in badge_lines]
    if not badge_lines:
        found.append("the README holds no badge of the registry; the version is not linked.")
    elif not badge:
        found.append("the badge of the registry names no version; the version is not linked.")
    for number, token, found_version in badge:
        if found_version != version:
            found.append(f"README.mbt.md:{number}: the badge names {token}, expected v{version}")

    for number, token, found_version in mentions:
        if family(found_version) == family(version) and found_version != version:
            found.append(f"moon.mod is at {version}, the README disagrees:")
            found.append(f"  README.mbt.md:{number}: {token} (expected v{version})")

    # The description of the manifest is the summary of the package on the
    # page of the registry, so it has to say the same things as the README.
    # These three checks do not depend on the versions of the document, so
    # they run even when the document names no version at all: a document
    # without a version and a description that disagrees with it are two
    # defects, and the script reports both of them.
    description = manifest_description(manifest)
    described = upstream_version(description)
    readme_upstream = upstream_version(readme)
    if readme_upstream is None:
        found.append("the README names no version of the upstream; the description cannot be checked against it.")
    elif described != readme_upstream:
        found.append(
            f"the description names DoWhy {described}, the README names DoWhy {readme_upstream}"
        )
    if (DEPENDENCY_CLAIM in description) != (DEPENDENCY_CLAIM in readme):
        found.append(
            "the description and the README disagree about the runtime dependency of the package"
        )
    if len(description) > DESCRIPTION_LIMIT:
        found.append(
            f"the description of the manifest holds {len(description)} characters; a summary holds "
            f"{DESCRIPTION_LIMIT} at most, because the list of the features is the Status table of "
            "the README"
        )
    return found


def another_of_the_family(version: str) -> str:
    """A version of the family of a version that is not the version itself."""
    head, _, patch = version.rpartition(".")
    other = "98" if patch == "99" else "99"
    return f"{head}.{other}"


def falsify(manifest: str, readme: str) -> int:
    """Prove that every check of the script is live.

    Every check is run against a tree that disagrees with itself, one at a
    time, and the script has to report the message of the defect every time.
    A tree that reports another defect is not a proof: the case has to name
    the message it expects, and the script has to report that one. The tree
    of the repository itself has to report none.
    """
    version = manifest_version(manifest)
    upstream = upstream_version(readme)
    cases = [
        (
            "a badge that is not the version of the manifest",
            manifest,
            readme.replace(f"v{version}.svg", "v9.9.9.svg"),
            ["the badge names v9.9.9, expected"],
        ),
        (
            "another version of the family of the manifest",
            manifest,
            readme + "\nthe release v%s of the day before\n" % another_of_the_family(version),
            [f"moon.mod is at {version}, the README disagrees:"],
        ),
        (
            "a README without a badge of the registry",
            manifest,
            readme.replace("mooncakes.io/assets/badge", "mooncakes.io/assets/no-badge"),
            ["the README holds no badge of the registry"],
        ),
        (
            "a README without a version",
            manifest,
            VERSION_PATTERN.sub("the version of the day", readme),
            [
                "the README does not mention any version",
                "the badge of the registry names no version",
            ],
        ),
        (
            "a description of another version of the upstream",
            manifest.replace("DoWhy 0.14", "DoWhy 0.15"),
            readme,
            [f"the description names DoWhy 0.15, the README names DoWhy {upstream}"],
        ),
        (
            "a description without the claim of the runtime dependency",
            manifest.replace(" with " + DEPENDENCY_CLAIM, ""),
            readme,
            ["the description and the README disagree about the runtime dependency"],
        ),
        (
            "a description that holds the list of the features",
            manifest.replace('description = "', 'description = "%s ' % ("word " * 200)),
            readme,
            ["the description of the manifest holds"],
        ),
        (
            "a README without a version and a description of another version of the upstream",
            manifest.replace("DoWhy 0.14", "DoWhy 0.15"),
            VERSION_PATTERN.sub("the version of the day", readme),
            [
                "the README does not mention any version",
                f"the description names DoWhy 0.15, the README names DoWhy {upstream}",
            ],
        ),
    ]
    green = []
    for name, tree_manifest, tree_readme, expected in cases:
        found = problems(tree_manifest, tree_readme)
        missing = [
            message for message in expected if not any(message in problem for problem in found)
        ]
        if not missing:
            print(f"RED  {name}")
        else:
            green.append(name)
            print(f"GREEN {name}")
            for message in missing:
                print(f"      it did not report: {message}")
    if green:
        print(f"--- {len(green)} check(s) stayed green: {', '.join(green)}")
        return 1
    if problems(manifest, readme):
        print("--- the tree of the repository does not agree with itself:")
        for problem in problems(manifest, readme):
            print(f"  {problem}")
        return 1
    print("the check refuses every tree that disagrees")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="prove that the check fails when the manifest and the README disagree",
    )
    args = parser.parse_args()

    manifest = manifest_text()
    readme = readme_text()

    if args.falsify:
        return falsify(manifest, readme)

    found = problems(manifest, readme)
    if found:
        for problem in found:
            print(problem)
        return 1

    print(f"moon.mod and README.mbt.md agree on v{manifest_version(manifest)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
