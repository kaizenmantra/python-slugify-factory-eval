import pytest
from slugify.slugify import slugify

def test_slugify_whitespace_only():
    # Test cases for whitespace-only inputs
    assert slugify("     ") == ""
    assert slugify("\t\n  ") == ""
    assert slugify(" \t \n ") == ""
    assert slugify("") == ""
