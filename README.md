# Beyond Clang

Research project for the Software Verification course: Can language models complement Clang Static Analyzer in finding bugs in C code.

**Author:** Katarina Brankovic (1105/24)

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

## Data

The project uses the [Juliet Test Suite for C/C++ v1.3](https://samate.nist.gov/SARD/test-suites/112)
from NIST. Download and unpack it, then point `JULIET_DIR` to its `testcases` folder
(default: `~/Downloads/C/testcases`):

```bash
export JULIET_DIR=/path/to/C/testcases
```

## Tests

```bash
uv run pytest
```
