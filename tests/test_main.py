"""Starter tests for my_package."""

from my_package.main import greet


def test_greet_default() -> None:
    assert greet() == "Hello, world!"


def test_greet_custom_name() -> None:
    assert greet("InfsBlue") == "Hello, InfsBlue!"
