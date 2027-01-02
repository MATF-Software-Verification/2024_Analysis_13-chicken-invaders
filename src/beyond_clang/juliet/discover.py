"""Find single-file C test cases in the Juliet test suite."""

import re
from dataclasses import dataclass
from pathlib import Path

from beyond_clang.config import CWES, JULIET_DIR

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


def discover_files(
    root: Path = JULIET_DIR, cwes: tuple[str, ...] = CWES
) -> list[JulietFile]:
    """Return all single-file C cases for the given CWEs, sorted by path."""
    files = []
    for cwe in cwes:
        for cwe_dir in root.glob(f"{cwe}_*"):
            for path in sorted(cwe_dir.rglob("*.c")):
                parsed = parse_filename(path)
                if parsed is None or "w32" in parsed.family:
                    continue
                files.append(parsed)
    return files
