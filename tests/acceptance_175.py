"""Operator's acceptance check for upstream issue #175.

Invokes the `slugify` CLI exactly as the bug report does and asserts
that `--regex-pattern` is honoured. The fix MUST take effect through
the public CLI entry point — patching the library while leaving the
CLI wiring broken will not satisfy this check.

The factory worker is not allowed to edit this file (it is not in
`allowed_files`), so this check is an independent verification.
"""
from __future__ import annotations

import subprocess
import sys


CMD = [
    sys.executable,
    "-m",
    "slugify",
    "--regex-pattern",
    r"[^-a-z0-9_]+",
    "___This is a test___",
]
EXPECTED = "___this-is-a-test___"


def main() -> int:
    proc = subprocess.run(CMD, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        sys.stderr.write(
            f"slugify CLI failed (exit {proc.returncode}):\n"
            f"--- stdout ---\n{proc.stdout}\n"
            f"--- stderr ---\n{proc.stderr}\n"
        )
        return 1
    got = proc.stdout.strip()
    if got != EXPECTED:
        sys.stderr.write(
            f"--regex-pattern was IGNORED by the CLI.\n"
            f"  expected: {EXPECTED!r}\n"
            f"  got:      {got!r}\n"
            f"--- stdout ---\n{proc.stdout}\n"
            f"--- stderr ---\n{proc.stderr}\n"
        )
        return 2
    print(f"ok: slugify --regex-pattern produced {got!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
