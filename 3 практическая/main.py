import random
import os

if not os.path.exists("stats"):
    os.mkdir("stats")

if not os.path.exists("stats/stat.txt"):
    with open("stats/stat.txt", "w", encoding="utf-8") as f:
        f.write("Статистика игр:\n")

def print_board(board):
    size = len(board)
    print("   ", end="")
    for i in range(size):
        print(i + 1, end="   ")
    print()

    print("  +" + "---+" * size)

    for i in range(size):
        print(i + 1, end=" | ")
        for j in range(size):
            print(board[i][j], end=" | ")
        print()
        print("  +" + "---+" * size)

def check_win(board, sym):
    size = len(board)

    for i in range(size):
        ok = True
        for j in range(size):
            if board[i][j] != sym:
                ok = False
        if ok: 
            return True

    for j in range(size):
        ok = True
        for i in range(size):
            if board[i][j] != sym:
                ok = False
        if ok:
            return True

    ok = True
    for i in range(size):
        if board[i][i] != sym:
            ok = False
    if ok:
        return True

    ok = True
    for i in range(size):
        if board[i][size - 1 - i] != sym:
            ok = False
    if ok:
        return True

    return False

def bot_move(board):
    size = len(board)

    for i in range(size):
        for j in range(size):
            if board[i][j] == " ":
                board[i][j] = "O"
                if check_win(board, "O"):
                    return
                board[i][j] = " "

    for i in range(size):
        for j in range(size):
            if board[i][j] == " ":
                board[i][j] = "X"
                if check_win(board, "X"):
                    board[i][j] = "O"
                    return
                board[i][j] = " "
    if size % 2 == 1:
        c = size // 2
        if board[c][c] == " ":
            board[c][c] = "O"
            return

    free = []
    for i in range(size):
        for j in range(size):
            if board[i][j] == " ":
                free.append((i, j))
    r, c = random.choice(free)
    board[r][c] = "O"

print("добро пожаловать в крестики-нолики!")

while True:
    print("1 - игрок против игрока")
    print("2 - игрок против бота")
    mode = input("выберите режим: ")

    while mode not in ("1", "2"):
        mode = input("введите 1 или 2: ")

    while True:
        try:
            size = int(input("Введите размер поля (например 3): "))
            if size >= 3:
                break
            else:
                print("Минимум 3!")
        except:
            print("Введите число!")

    board = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(" ")
        board.append(row)

    current = random.choice(["X", "O"])
    print("Первым ходит:", current)

    game_over = False

    while not game_over:
        print_board(board)

        if mode == "2" and current == "O":
            print("Ход бота...")
            bot_move(board)

        else:
            print("Ход игрока", current)
            ok = False
            while not ok:
                try:
                    x, y = input("введите строку и столбец: ").split()
                    x = int(x) - 1
                    y = int(y) - 1
                    if x < 0 or x >= size or y < 0 or y >= size:
                        print("Координаты вне поля!")
                    elif board[x][y] != " ":
                        print("Клетка занята!")
                    else:
                        board[x][y] = current
                        ok = True
                except:
                    print("введите два числа!")

        if check_win(board, current):
            print_board(board)
            print("победил", current)
            with open("stats/stat.txt", "a", encoding="utf-8") as f:
                f.write(f"победил {current} на поле {size}x{size}\n")
            game_over = True
            continue

        full = True
        for i in range(size):
            for j in range(size):
                if board[i][j] == " ":
                    full = False

        if full:
            print_board(board)
            print("ничья!")
            with open("stats/stat.txt", "a", encoding="utf-8") as f:
                f.write(f"ничья на поле {size}x{size}\n")
            game_over = True
            continue

        # смена игрока
        current = "O" if current == "X" else "X"

    again = input("сыграть ещё раз? (y/n): ")
    if again.lower() != "y":
        print("Пока!")
        break
