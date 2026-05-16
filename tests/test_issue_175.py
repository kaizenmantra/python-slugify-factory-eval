import subprocess
import sys


def test_cli_respects_regex_pattern():
    """
    Ensure the `--regex-pattern` flag works as intended in the CLI.
    """
    command = [
        sys.executable, "-m", "slugify.__main__",
        "--regex-pattern", "[^-a-z0-9_]+",
        "___This is a test___"
    ]
    result = subprocess.run(command, text=True, capture_output=True, check=True)
    assert result.stdout.strip() == "___this-is-a-test___"
