import sys
from stats import word_counter
from stats import char_counter
from stats import report

def get_book_text(file):
    with open(file) as f:
        contents = f.read()
    return contents

def main(): 
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    print("============ BOOKBOT ============\n",
          "Analyzing book found at books/frankenstein.txt...\n",
          "----------- Word Count ----------",
          sep=''
          )
    book = get_book_text(sys.argv[1])
    word_count = word_counter(book)
    print("--------- Character Count -------",        
          sep=''
          )
    character_count = char_counter(book)
    final_report = report(character_count)
    for n in final_report:
        if n["char"].isalpha() != True:
            continue
        print(f"{n["char"]}: {n["num"]}")
    print("============= END ===============")


main()

