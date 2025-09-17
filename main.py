import sys
from stats import get_word_count, count_chars, sort_dict


def get_book_text(filepath:str):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        path = sys.argv[1]
        text = get_book_text(path)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {path}...")
        print("----------- Word Count ----------")
        num_words = get_word_count(text)
        print(f"Found {num_words} total words")
        chars_dict = count_chars(text)
        sorted_dict = sort_dict(chars_dict)
        print("--------- Character Count -------")
        for letter in sorted_dict:
            print(f'{letter["char"]}: {letter["num"]}')
        print("============= END ===============")

main()
