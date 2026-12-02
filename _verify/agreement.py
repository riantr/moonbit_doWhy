"""The form in which a document publishes a number the port does not agree on.

The port and the upstream do not agree exactly on every number: the dual of a
loss that is not strictly convex, the order of the summations of a gradient
and the folds of a cross validation all move the last digits of a result. The
documents publish the digits of that difference, because a reader has to know
how far the two agree.

The form of those digits has to be the same every time, or the checker cannot
compare the document with the measurement. The form is the number with the
given number of significant digits and the exponent of one digit: `6.9e-8`
and not `6.9e-08`. A number that is published with its decimals has its
decimals written out.

The reference scripts carry the published form of their measurement as a
constant, and they compare it with the measurement of their run. The constant
is therefore verified by every run of the script, and the checker of the
published counts reads the constant and requires the document to state it.
"""

from __future__ import annotations

import re

EXPONENT = re.compile(r"e([-+])0(\d)$")


def digits(value: float, significant: int = 2) -> str:
    """The published form of a number.

    The number with the given number of significant digits, and the exponent
    of one digit.
    """
    return EXPONENT.sub(r"e\1\2", "{:.{n}g}".format(value, n=significant))


def decimals(value: float, places: int) -> str:
    """The published form of a number that is written with its decimals."""
    return "{:.{n}f}".format(value, n=places)


def agrees(value: float, published: str, significant: int = 2) -> bool:
    """Whether the measurement and the published form are the same number."""
    return digits(value, significant) == published


def agrees_with_decimals(value: float, published: str, places: int) -> bool:
    """Whether the measurement and the published form are the same number."""
    return decimals(value, places) == published


def report(name: str, value: float, published: str, significant: int = 2) -> bool:
    """Print the measurement and say whether it is the published one.

    The name is the name of the measurement, so that the reader of the output
    knows which number is meant.
    """
    print("the {} = {!r}".format(name, value))
    if agrees(value, published, significant):
        return True
    print(
        "the {} is {!r}, and the published form is {}".format(name, value, published)
    )
    return False


def report_with_decimals(
    name: str, value: float, published: str, places: int
) -> bool:
    """Print the measurement and say whether it is the published one."""
    print("the {} = {!r}".format(name, value))
    if agrees_with_decimals(value, published, places):
        return True
    print(
        "the {} is {!r}, and the published form is {}".format(name, value, published)
    )
    return False
