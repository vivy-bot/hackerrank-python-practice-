def count_substring(string, sub_string):
    s1 = set(string)
    s2 = set(sub_string)

    return len(s1.intersection(s2))


if __name__ == "__main__":
    string = input().strip()
    sub_string = input().strip()

    count = count_substring(string, sub_string)
    print(count)
