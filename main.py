from stats import get_book_word_count
from stats import get_number_of_characters
from stats import get_sorted_dictionary_list

import sys

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
        return file_contents
#'books/frankenstein.txt'

def main():

    if len(sys.argv) < 2 or len(sys.argv) > 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    elif len(sys.argv) == 2:
        book_path = sys.argv[1]
        book_word_count = get_book_word_count(get_book_text(book_path))

        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(f"Found {book_word_count} total words")
        print("--------- Character Count -------")
        sorted_char_dict_list = get_sorted_dictionary_list(get_number_of_characters(get_book_text(book_path)))

        for char_dict in sorted_char_dict_list:
            if str(char_dict['key']).isalpha():
                print(f"{char_dict['key']}: {char_dict['count']}")

main()