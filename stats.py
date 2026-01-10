print("stats module loaded")

def get_num_words(book_text):
    words = book_text.split()
    wordcount = 0
    for i in words:
        wordcount += 1
    return wordcount

