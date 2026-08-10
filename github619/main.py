def greet(name: str | None = "world") -> str:
    """Return a friendly greeting."""
    if not isinstance(name, str):
        effective_name = "world"
    else:
        effective_name = name.strip() or "world"
    return f"Hello, {effective_name}!"


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
