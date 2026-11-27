def перевірити(n, перестановка):
    стек = []
    наступний = 1

    for вагон in перестановка:
        while наступний <= n and (not стек or стек[-1] != вагон):
            стек.append(наступний)
            наступний += 1

        if стек and стек[-1] == вагон:
            стек.pop()
        else:
            return "No"

    return "Yes"


while True:
    n = int(input())

    if n == 0:
        break

    while True:
        рядок = input()

        if рядок == "0":
            break

        перестановка = list(map(int, рядок.split()))

        print(перевірити(n, перестановка))

    print()
