

def get_num_words(book_text):
    words = book_text.split()
    wordcount = 0
    for i in words:
        wordcount += 1
    return wordcount

def get_character_count(text):
    lowercase_characters = text.lower()
    counted_characters = {
    }
    for i in lowercase_characters:
        if i in counted_characters:
            counted_characters[i] += 1
        else:
            counted_characters[i] = 1
    return counted_characters
