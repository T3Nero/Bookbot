from stats import get_num_words, get_num_characters, get_sorted_dictionary

def main():
    book_path = "books/frankenstein.txt"
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    chars_dict = get_num_characters(book_text)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    get_sorted_dictionary(chars_dict)
    
    print("============= END ===============")
    
    
def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents

main()