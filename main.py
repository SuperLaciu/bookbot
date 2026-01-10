from stats import get_num_words
from stats import get_character_count

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents
    

def main():
    words_from_book = get_book_text("./books/frankenstein.txt")
    wordcount = get_num_words(words_from_book)
    characters = get_character_count(words_from_book)
    print("Found",wordcount,"total words")
    print(characters)

main()