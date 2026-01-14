import sys
from stats import get_num_words
from stats import get_character_count
from stats import get_sorted_characters

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents
    

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filepath = sys.argv[1]
        words_from_book = get_book_text(filepath)
        wordcount = get_num_words(words_from_book)
        characters = get_character_count(words_from_book)
        sorted_characters = get_sorted_characters(characters)
        print("Found",wordcount,"total words")
        for i in sorted_characters:
            ch = i["char"]
            count = i["num"]
            if ch.isalpha():
                print(f"{ch}: {count}")

main()