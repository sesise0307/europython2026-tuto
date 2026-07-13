"""Count lines, words, characters in a file.

This is a simplified version of the Unix `wc` command."""

import argparse
from .wc_count import count


def main():
    """Main function to parse arguments and call the count function."""
    parser = argparse.ArgumentParser(description='Count lines, words, characters in a file.')
    parser.add_argument('file', help='Path to the file to count')
    args = parser.parse_args()
    num_lines, num_words, num_chars = count(args.file)
    print(f'Lines: {num_lines}')
    print(f'Words: {num_words}')
    print(f'Characters: {num_chars}')


if __name__ == '__main__':
    main()
