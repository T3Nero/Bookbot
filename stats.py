def get_num_words(filepath):
        words = filepath.split()
        return len(words)

def get_num_characters(filepath):
    words = filepath
    chars = []
    dict = {}

    for word in words:
        chars = list(word.lower()) # breaks each word down to each character e.g. (t, e, s, t)

        for char in chars:
            if char in dict:
                dict[char] += 1
            else:
                dict[char] = 1
    return dict
        
def get_sorted_dictionary(dict):
    num = 0
    sorted_list = []

    for key in dict:
        num = dict[key]
        sorted_list.append({"char": key, "num": num})

    sorted_list.sort(key=sort_on, reverse=True)

    for item in sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")
         
    


def sort_on(items):
     return items["num"]       