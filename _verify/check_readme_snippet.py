"""The program of the quick start of the README is compiled by the tree.

The README publishes a program, and a program that a reader copies has to
compile. The file `src/tests/readme_quick_start_test.mbt` holds the program of
the README with its `fn main` replaced by the name of a function, and every
test suite of the tree compiles and runs it. This script requires the file to
hold the program of the README, so that the two cannot drift apart.

The example of the repository, `src/examples/quick_start.mbt`, begins with the
program of the README and goes on with a placebo refutation and a binary
outcome. This script requires that too, so that the program a reader copies and
the program the repository runs are the same program.

The two are compared by their code and not by their layout: the formatter of
the toolchain writes the program of the tree in its own layout, and the README
lays it out for a reader. The layout is dropped, and so are the commas that
the formatter writes before a closing bracket.

The script has a `--falsify` mode, which requires the check to refuse a twin
and an example that differ from the README, to show that it goes red.

Usage:
    python _verify/check_readme_snippet.py
    python _verify/check_readme_snippet.py --falsify
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
README = ROOT / "README.mbt.md"
TWIN = ROOT / "src" / "tests" / "readme_quick_start_test.mbt"
EXAMPLE = ROOT / "src" / "examples" / "quick_start.mbt"

# The name the function of the twin carries. The script replaces the `fn main`
# of the README with it, so the twin is the program of the README.
NAME = "readme_quick_start"

# The header of the program of the README and of the example of the repository.
HEADER = "fn main {"

BLOCK = re.compile(r"```moonbit\n(.*?)```", re.DOTALL)

# The comma that the formatter writes before a closing bracket.
TRAILING_COMMA = re.compile(r",(?=[\)\]\}])")


def the_program_of_the_readme() -> str:
    """The program of the quick start of the README."""
    blocks = BLOCK.findall(README.read_text(encoding="utf-8"))
    programs = [block.rstrip("\n") for block in blocks if "fn main" in block]
    if len(programs) != 1:
        raise SystemExit(f"the README holds {len(programs)} program blocks")
    program = programs[0]
    if "fn main {" not in program:
        raise SystemExit("the program of the README does not hold fn main")
    return program


def the_twin_of_the_program(program: str) -> str:
    """The program of the README as the twin of the tree holds it.

    The `fn main` of the README is the name of the function of the twin, and
    the lines that name the file of the consumer are dropped, because the file
    of the twin has another name.
    """
    lines = [line for line in program.split("\n") if not line.startswith("// cmd/")]
    text = "\n".join(lines)
    return text.replace("fn main {", "fn %s() -> Unit {" % NAME, 1)


def the_code(text: str) -> str:
    """The code of a text: without its layout and without the trailing commas."""
    return TRAILING_COMMA.sub("", "".join(text.split()))


def the_body_of_the_program(program: str) -> str:
    """The body of the program of the README.

    The body is the program without its header and without the brace that
    closes it, so that it can be compared with the body of the example of the
    repository: the example goes on after the program of the README.
    """
    return the_body(program, "the program of the README")


def the_body_of_the_example(example: str) -> str:
    """The body of the example of the repository."""
    return the_body(example, "the example of the repository")


def the_body(text: str, what: str) -> str:
    """The body of a program: without its header and without its closing brace."""
    if HEADER not in text:
        raise SystemExit("%s does not hold %s" % (what, HEADER))
    body = text.split(HEADER, 1)[1]
    end = body.rfind("}")
    if end < 0:
        raise SystemExit("%s has no closing brace" % what)
    return body[:end]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--falsify",
        action="store_true",
        help="require the check to refuse a twin and an example that differ "
        "from the README, to show that it goes red",
    )
    arguments = parser.parse_args()

    program = the_program_of_the_readme()
    twin = the_twin_of_the_program(program)

    if not TWIN.exists():
        print(f"the twin of the program is missing: {TWIN}")
        return 1
    text = TWIN.read_text(encoding="utf-8")

    if not EXAMPLE.exists():
        print(f"the example of the repository is missing: {EXAMPLE}")
        return 1
    example = EXAMPLE.read_text(encoding="utf-8")

    if arguments.falsify:
        # A twin that differs from the README: the check has to refuse it.
        broken = twin.replace(
            "fn %s() -> Unit {" % NAME, "fn %s_of_the_readme() -> Unit {" % NAME, 1
        )
        if broken == twin:
            print("the falsifying run cannot break the twin")
            return 2
        if the_code(broken) in the_code(text):
            print("the check does not refuse a twin that differs from the README")
            return 2
        print("the check refuses a twin that differs from the README")
        # An example that differs from the README: the check has to refuse it.
        body = the_body_of_the_example(example)
        broken_body = body.replace(
            'identify_effect("backdoor")', 'identify_effect("frontdoor")', 1
        )
        if broken_body == body:
            print("the falsifying run cannot break the example")
            return 2
        if the_code(the_body_of_the_program(program)).startswith(the_code(broken_body)):
            print("the check does not refuse an example that differs from the README")
            return 2
        print("the check refuses an example that differs from the README")
        return 1

    if the_code(twin) not in the_code(text):
        print("the twin of the program does not hold the program of the README:")
        print("  the program of the README is %d byte(s) of code" % len(the_code(twin)))
        print("  the twin is %d byte(s) of code" % len(the_code(text)))
        for number, line in enumerate(twin.split("\n"), start=1):
            if line.strip() and the_code(line) not in the_code(text):
                print("  the line %d of the program is not in the twin: %s" % (number, line))
        return 1

    body_of_the_readme = the_code(the_body_of_the_program(program))
    body_of_the_example = the_code(the_body_of_the_example(example))
    if not body_of_the_example.startswith(body_of_the_readme):
        print("the example of the repository does not begin with the program of the README:")
        print("  the program of the README is %d byte(s) of code" % len(body_of_the_readme))
        print("  the example is %d byte(s) of code" % len(body_of_the_example))
        for number, line in enumerate(program.split("\n"), start=1):
            if line.strip() and the_code(line) not in body_of_the_example:
                print("  the line %d of the program is not in the example: %s" % (number, line))
        return 1

    print("the program of the quick start of the README is compiled by the tree")
    print("the example of the repository begins with the program of the README")
    return 0


if __name__ == "__main__":
    sys.exit(main())
