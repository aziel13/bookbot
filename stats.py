def get_book_word_count(book_text):
    book_text_split = book_text.split()

    return  len(book_text_split)

def get_number_of_characters(book_text):

    char_dict = {}
    book_text_split = book_text.split()

    for word in book_text_split:
        char_list = list(word)

        for char in char_list:
            char = char.lower()

            if char in char_dict:
                char_dict[char] += 1
            else:
                char_dict[char] = 1

    return char_dict

def sort_on(dictionary):
    return dictionary["count"]

def get_sorted_dictionary_list(char_dict):

    dictionary_list = []

    for char, count in char_dict.items():
        current_char_dict = {"key":char,"count":count}
        dictionary_list.append(current_char_dict)

    dictionary_list.sort(reverse=True, key=sort_on)

    return dictionary_list