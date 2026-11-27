class Стек:
    def __init__(self):
        self.значення = None
        self.попередній = None
        self.розмір = 0

    def push(self, n):
        новий = Стек()
        новий.значення = n
        новий.попередній = self.значення
        self.значення = новий
        self.розмір += 1

    def pop(self):
        if self.розмір == 0:
            return "error"

        результат = self.значення.значення
        self.значення = self.значення.попередній
        self.розмір -= 1
        return результат

    def back(self):
        if self.розмір == 0:
            return "error"

        return self.значення.значення

    def size(self):
        return self.розмір

    def clear(self):
        self.значення = None
        self.розмір = 0


стек = Стек()

while True:
    команда = input().split()

    if команда[0] == "push":
        стек.push(int(команда[1]))
        print("ok")

    elif команда[0] == "pop":
        print(стек.pop())

    elif команда[0] == "back":
        print(стек.back())

    elif команда[0] == "size":
        print(стек.size())

    elif команда[0] == "clear":
        стек.clear()
        print("ok")

    elif команда[0] == "exit":
        print("bye")
        break
