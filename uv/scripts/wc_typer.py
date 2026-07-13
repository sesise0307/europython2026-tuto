# /// script
# dependencies = [
#   "typer"
# ]
# ///
"""Count lines, words, characters in a file.

This is simplified version of the Unix `wc` command."""

from pathlib import Path

import typer

from wc_count import count


def main(file_path: Path) -> None:
    """ "Count lines, words, characters in a file.

    This is a simplified version of the Unix `wc` command."""
    num_lines, num_words, num_chars = count(file_path)
    print(f"Lines: {num_lines}")
    print(f"Words: {num_words}")
    print(f"Characters: {num_chars}")


if __name__ == "__main__":
    typer.run(main)
