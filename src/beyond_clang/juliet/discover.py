"""Find single-file C test cases in the Juliet test suite."""

import re
from dataclasses import dataclass
from pathlib import Path

FILENAME_RE = re.compile(
    r"^(?P<cwe>CWE\d+)_\w+?__(?P<family>\w+)_(?P<variant>\d{2})\.c$"
)


@dataclass(frozen=True)
class JulietFile:
    """A single-file Juliet test case."""

    path: Path
    cwe: str
    family: str
    variant: str


def parse_filename(path: Path) -> JulietFile | None:
    """Parse a Juliet file name, or return None if it is not a single-file C case."""
    match = FILENAME_RE.match(path.name)
    if match is None:
        return None
    return JulietFile(
        path=path,
        cwe=match["cwe"],
        family=match["family"],
        variant=match["variant"],
    )
