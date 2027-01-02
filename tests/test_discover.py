from pathlib import Path

import pytest

from beyond_clang.juliet.discover import JulietFile, discover_files, parse_filename


def test_parse_filename_extracts_cwe_family_and_variant():
    path = Path("CWE401_Memory_Leak__char_malloc_01.c")

    assert parse_filename(path) == JulietFile(
        path=path, cwe="CWE401", family="char_malloc", variant="01"
    )


@pytest.mark.parametrize(
    "name",
    [
        "CWE416_Use_After_Free__malloc_free_char_63a.c",
        "CWE416_Use_After_Free__malloc_free_char_43.cpp",
        "CWE369_s01.bat",
        ".DS_Store",
    ],
)
def test_parse_filename_rejects_non_single_file_c_cases(name):
    assert parse_filename(Path(name)) is None


def test_discover_files_finds_nested_files_and_skips_excluded(tmp_path):
    names = [
        "CWE369_Divide_by_Zero/s01/CWE369_Divide_by_Zero__int_zero_divide_01.c",
        "CWE369_Divide_by_Zero/CWE369_Divide_by_Zero__float_rand_02.c",
        "CWE369_Divide_by_Zero/CWE369_Divide_by_Zero__int_zero_divide_51a.c",
        "CWE690_NULL_Deref_From_Return/CWE690_NULL_Deref_From_Return__char_calloc_01.c",
        "CWE690_NULL_Deref_From_Return/CWE690_NULL_Deref_From_Return__w32_wfopen_01.c",
        "CWE121_Stack_Based_Buffer_Overflow/CWE121_Stack_Based_Buffer_Overflow__char_01.c",
    ]
    for name in names:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()

    files = discover_files(root=tmp_path, cwes=("CWE369", "CWE690"))

    assert [f.path.name for f in files] == [
        "CWE369_Divide_by_Zero__float_rand_02.c",
        "CWE369_Divide_by_Zero__int_zero_divide_01.c",
        "CWE690_NULL_Deref_From_Return__char_calloc_01.c",
    ]
