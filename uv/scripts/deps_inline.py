# /// script
# dependencies = [
#   "typer"
# ]
# ///

"""Script with inline-specified  dependencies."""

import typer


def add(x: int, y: int) -> int:
    """Add two numbers."""
    return x + y


def main(x: int, y: int) -> int:
    """Show sum of `x` and `y`."""
    print(f"The sum of {x} and {y} is: {add(x, y)}")


if __name__ == "__main__":
    typer.run(main)
