from beyond_clang.juliet.sanitize import strip_comments


def test_strip_comments_removes_line_and_block_comments():
    code = "int a; // note\n/* multi\n line */int b;"

    assert strip_comments(code) == "int a;  \n int b;"


def test_strip_comments_keeps_comment_markers_inside_strings():
    code = 'printLine("a /* b */ // c");'

    assert strip_comments(code) == code


def test_strip_comments_handles_quote_char_literal():
    code = "char q = '\"'; /* x */ int a;"

    assert strip_comments(code) == "char q = '\"';   int a;"
