from stats import get_num_words, get_num_characters, get_sorted_dictionary

def main():
    import sys

    if len(sys.argv) == 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    num_words = get_num_words(book_text)
    chars_dict = get_num_characters(book_text)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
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