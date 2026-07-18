"""Tests for the greeting utility."""

from greet import greeting, greet_many


def test_greeting_with_name():
    assert greeting("Robert") == "Hello, Robert!"


def test_greeting_strips_whitespace():
    assert greeting("  Robert  ") == "Hello, Robert!"


def test_greeting_empty_string():
    assert greeting("") == "Hello there!"


def test_greeting_whitespace_only():
    assert greeting("   ") == "Hello there!"


def test_greet_many_multiple_names():
    assert greet_many(["Ada", "Grace"]) == ["Hello, Ada!", "Hello, Grace!"]


def test_greet_many_applies_greeting_rules():
    assert greet_many(["  Ada  ", ""]) == ["Hello, Ada!", "Hello there!"]


def test_greet_many_empty_list():
    assert greet_many([]) == []
