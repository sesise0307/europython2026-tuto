# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "typer>=0.25.1",
# ]
# ///
"""Script with external dependencies."""


import typer


def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y


def main(x: int, y: int) -> int:
    """Show sum of `x` and `y`."""
    print(f"The sum of {x} and {y} is: {add(x, y)}")


if __name__ == "__main__":
    typer.run(main)
