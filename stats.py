def get_num_words(book_text):
    words = book_text.split()
    return len(words)

def get_num_chars(book_text):
    char_count = {}
    for c in book_text:
        c_lower = c.lower()
        if c_lower in char_count:
            char_count[c_lower] += 1
        else:
            char_count[c_lower] = 1
    return char_count

def sort_on(chars):
    return chars["num"]

def sort_dict(char_counts):
    sorted_list = []
    for char in char_counts:
        char_dict = {}
        num = char_counts[char]
        char_dict["char"] = char
        char_dict["num"] = num
        sorted_list.append(char_dict)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
