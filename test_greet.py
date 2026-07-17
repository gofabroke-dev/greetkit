"""Tests for the greeting utility."""

from greet import greeting


def test_greeting_with_name():
    assert greeting("Robert") == "Hello, Robert!"


def test_greeting_strips_whitespace():
    assert greeting("  Robert  ") == "Hello, Robert!"


def test_greeting_empty_string():
    assert greeting("") == "Hello there!"


def test_greeting_whitespace_only():
    assert greeting("   ") == "Hello there!"
