"""Main entrypoint for my_package."""


def greet(name: str = "world") -> str:
    """Return a greeting message."""
    return f"Hello, {name}!"


def main() -> None:
    """Run the CLI entrypoint."""
    print(greet())


if __name__ == "__main__":
    main()
