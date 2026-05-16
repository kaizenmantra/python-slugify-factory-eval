"""Operator's acceptance check for upstream issue #167.

Verifies that the README's workflow-status badge IMAGE and LINK
reference the same workflow file. The bug report does not dictate
WHICH file to align to (ci.yml or main.yml is acceptable); the
constraint is only that the two references agree.
"""
from __future__ import annotations

import pathlib
import re
import sys


_README = pathlib.Path(__file__).resolve().parents[1] / "README.md"
_IMG_RE = re.compile(
    r"^\[status-image\]:\s*\S+?/actions/workflows/(?P<wf>[^/\s]+)/badge\.svg",
    re.MULTILINE,
)
_LINK_RE = re.compile(
    r"^\[status-link\]:\s*\S+?/actions/workflows/(?P<wf>[^/\s]+?)\s*$",
    re.MULTILINE,
)


def main() -> int:
    if not _README.exists():
        sys.stderr.write(f"README not found at {_README}\n")
        return 1
    text = _README.read_text(encoding="utf-8")
    img_m = _IMG_RE.search(text)
    lnk_m = _LINK_RE.search(text)
    if not img_m:
        sys.stderr.write("status-image reference not found in README\n")
        return 2
    if not lnk_m:
        sys.stderr.write("status-link reference not found in README\n")
        return 3
    img_wf = img_m.group("wf")
    lnk_wf = lnk_m.group("wf")
    if img_wf != lnk_wf:
        sys.stderr.write(
            f"badge image and link disagree: image={img_wf!r}, link={lnk_wf!r}\n"
        )
        return 4
    print(f"ok: badge image + link both reference {img_wf!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
