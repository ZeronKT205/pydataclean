"""Chạy thật mọi ví dụ ``python`` trong README.md và docs/ để chống tài liệu mục nát.

Quy ước:
- Các khối ```python trong cùng một tệp chạy lần lượt trên cùng một namespace,
  giống như người đọc chép từng bước của Tutorial vào một tệp.
- Nếu khối fenced code ngay sau một khối ```python là khối ```text, nội dung in ra
  (stdout) của khối python phải khớp với khối text đó.
"""

from __future__ import annotations

import contextlib
import io
import re
import warnings
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOC_FILES = [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]
FENCE = re.compile(r"^```([\w-]*)[^\n]*\n(.*?)^```[ \t]*$", re.S | re.M)


def iter_blocks(text: str):
    """Trả về danh sách (ngôn_ngữ, nội_dung, số_dòng, vị_trí_bắt_đầu, vị_trí_kết_thúc)."""
    return [
        (m.group(1), m.group(2), text.count("\n", 0, m.start()) + 1, m.start(2), m.end(2))
        for m in FENCE.finditer(text)
    ]


def run_examples(path: Path):
    """Chạy các khối python của một tệp, trả về (khối_python, khối_text_kế_tiếp, stdout)."""
    blocks = iter_blocks(path.read_text(encoding="utf-8"))
    namespace: dict = {"__name__": "__docs__"}
    results = []
    for i, (lang, code, line, _start, _end) in enumerate(blocks):
        if lang != "python":
            continue
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer), warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            try:
                exec(compile(code, f"{path.name}:{line}", "exec"), namespace)
            except Exception as exc:  # noqa: BLE001 - báo lỗi kèm vị trí trong tài liệu
                raise AssertionError(f"{path.relative_to(ROOT)}:{line} lỗi khi chạy: {exc!r}") from exc
        nxt = blocks[i + 1] if i + 1 < len(blocks) and blocks[i + 1][0] == "text" else None
        results.append(((lang, code, line), nxt, buffer.getvalue()))
    return results


def _normalize(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.strip("\n").splitlines())


@pytest.mark.parametrize("path", DOC_FILES, ids=lambda p: str(p.relative_to(ROOT)))
def test_documentation_examples_run_and_match_output(path):
    for (_lang, _code, line), expected, output in run_examples(path):
        if expected is not None:
            assert _normalize(output) == _normalize(expected[1]), (
                f"{path.relative_to(ROOT)}:{line}: kết quả in ra không khớp khối text "
                f"ở dòng {expected[2]}.\n--- thực tế ---\n{output}"
            )
