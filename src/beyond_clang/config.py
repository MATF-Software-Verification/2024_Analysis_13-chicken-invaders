"""Project-wide constants."""

import os
from pathlib import Path

JULIET_DIR = Path(
    os.environ.get("JULIET_DIR", Path.home() / "Downloads" / "C" / "testcases")
)

CWES = ("CWE369", "CWE401", "CWE415", "CWE416", "CWE457", "CWE476", "CWE690")
