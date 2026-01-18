if __name__ == "__main__":
    record = []

    for _ in range(int(input())):
        name = input()
        score = float(input())
        record.append([name, score])

    second_lowest = sorted(set([s for n, s in record]))[1]

    names = sorted([n for n, s in record if s == second_lowest])

    for name in names:
        print(name)
