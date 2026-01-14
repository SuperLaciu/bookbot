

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

def sort_on(items):
    return items["num"]

def get_sorted_characters(items):
    character_list = []
    counted_characters = items
    temp_dict = {}
    for i in counted_characters:
        temp_dict = {"char": i, "num": counted_characters[i]}
        character_list.append(temp_dict)
    character_list.sort(reverse=True, key=sort_on)
    return character_list
    