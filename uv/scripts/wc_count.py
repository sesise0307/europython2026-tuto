"""Count lines, words, characters in a file.

This is a simplified version of the Unix `wc` command."""


from pathlib import Path


def count(file_path):
    """Count lines, words, characters in a file."""
    text = Path(file_path).read_text()
    lines = text.splitlines()
    num_lines = len(lines)
    num_words = len(text.split())
    num_chars = len(text)
    return num_lines, num_words, num_chars
