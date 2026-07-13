"""Count tests for simplewc."""

from simplewc.wc_count import count


def test_count(tmp_path):
    """Test the count function."""


    # Create a temporary file with known content
    file_path = tmp_path / "test.txt"
    file_path.write_text('Hello world\nThis is a test file.\n')

    # Call the count function
    num_lines, num_words, num_chars = count(file_path)

    # Assert the expected results
    assert num_lines == 2
    assert num_words == 7
    assert num_chars == 33
