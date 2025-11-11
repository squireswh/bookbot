from stats import count_words, count_letters, generate_report_list, sort_on
import sys


def get_book_text(filepath: str) -> str:
    file_contents = ""
    with open(filepath) as f:
        # do something with f (the file) here
        file_contents = f.read()
    return file_contents


def main():
    filepath = ""
    argv = sys.argv
    i = len(argv)
    if i < 2:
        # print(f"ERROR: bookbot requires 2 arguments but obly found {i}")
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    filepath = argv[1]
    # print(f"Debug: filepath={filepath}")
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    num_words = count_words(get_book_text(filepath))
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words.")
    print("--------- Character Count -------")
    letters_dic = count_letters(get_book_text(filepath))
    # print(f"Debug: letters_dic={letters_dic}")
    report_list = generate_report_list(letters_dic)
    report_list.sort(reverse=True, key=sort_on)
    for dic in report_list:
        the_ch = dic["char"]
        the_count = dic["num"]
        if not the_ch.isalpha():
            continue
        else:
            print(f"{the_ch}: {the_count}")


if __name__ == "__main__":
    main()
