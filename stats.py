def count_words(book_text: str) -> int:
    words = book_text.split()
    result = len(words)
    return result


def count_letters(book_text: str):
    new_dic = {}
    words = book_text.split(" ")
    num_words = len(words)
    if num_words == 0:
        return new_dic
    for word in words:
        l = len(word)
        for i in range(0, l):
            the_ch = word[i:i+1].lower()
            if not the_ch in new_dic:
                new_dic[the_ch] = 1
            else:
                new_dic[the_ch] = new_dic[the_ch] + 1
    return new_dic


def generate_report_list(d):
    result = []
    key_name = "char"
    value_name = "num"
    for k, v in d.items():
        temp_result = {}
        temp_result[key_name] = k
        temp_result[value_name] = v
        result.append(temp_result)
    return result


def sort_on(items):
    return items["num"]
