import sys

from stats import (
    character_count,
    chars_dict_to_sorted_list,
    word_count,
)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]

    text = get_book_text(book_path)
    num_words = word_count(text)
    char_dict = character_count(text)
    chars_sorted_list = chars_dict_to_sorted_list(char_dict)
    print_report(book_path, num_words, chars_sorted_list)

def get_book_text(file_path: str) -> str:
    try:
        with open(file_path) as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}")
        sys.exit(1)

def print_report(book_path: str, num_words: int, chars_sorted_list: list[tuple[str, int]]
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words:,} total words")
    print("--------- Character Count -------")
    for char, count in chars_sorted_list:
        if char.isalpha():
            print(f"{char}: {count:,}")
    print("============= END ===============")

if __name__ == "__main__":
    main()
