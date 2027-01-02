"""Turn Juliet examples into clean examples."""

import re

_COMMENT_OR_LITERAL_RE = re.compile(
    r"//[^\n]*"  # line comment
    r"|/\*.*?\*/"  # block comment
    r'|"(?:\\.|[^"\\])*"'  # string literal
    r"|'(?:\\.|[^'\\])*'",  # char literal
    re.DOTALL,
)


def strip_comments(code: str) -> str:
    """Remove C comments, leaving string and char literals untouched."""

    def replace(match: re.Match[str]) -> str:
        text = match.group(0)
        return " " if text.startswith("/") else text

    return _COMMENT_OR_LITERAL_RE.sub(replace, code)
