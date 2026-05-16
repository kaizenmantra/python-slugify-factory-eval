import subprocess
import sys


def test_cli_regex_pattern():
    """Test that the CLI respects the --regex-pattern argument."""
    command = [
        sys.executable, "-m", "slugify",
        "--regex-pattern", "[^-a-z0-9_]+",
        "___This is a test___"
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    assert result.returncode == 0
    assert result.stdout.strip() == "___this-is-a-test___"
