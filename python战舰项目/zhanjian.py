import random

# 游戏配置（和原版一致 5*5棋盘，3艘船）
BOARD_SIZE = 5
NUM_SHIPS = 3

def create_board():
    """生成空白棋盘，'O' 代表未知海域"""
    board = []
    for i in range(BOARD_SIZE):
        row = ["O"] * BOARD_SIZE
        board.append(row)
    return board

def print_board(board):
    """打印棋盘界面"""
    print("  0 1 2 3 4")
    for index, row in enumerate(board):
        print(str(index) + " " + " ".join(row))

def place_ships():
    """随机生成战舰坐标，返回存放战舰位置的集合"""
    ships = set()
    while len(ships) < NUM_SHIPS:
        r = random.randint(0, BOARD_SIZE - 1)
        c = random.randint(0, BOARD_SIZE - 1)
        ships.add((r, c))
    return ships

def get_guess():
    """读取玩家输入，做输入校验"""
    while True:
        try:
            guess_r = int(input("Enter Row (0-4): "))
            guess_c = int(input("Enter Col (0-4): "))
            if 0 <= guess_r < BOARD_SIZE and 0 <= guess_c < BOARD_SIZE:
                return guess_r, guess_c
            else:
                print("Out of bounds! Please enter between 0 and 4")
        except ValueError:
            print("Invalid input! Enter a number.")

def game_loop():
    print("===== BATTLESHIP =====")
    print(f"Board size: {BOARD_SIZE}x{BOARD_SIZE} | Total ships: {NUM_SHIPS}")
    print("O = Unknown | X = Hit | - = Miss\n")

    board = create_board()
    ship_positions = place_ships()
    hits = set()
    guesses = 0

    while len(hits) < NUM_SHIPS:
        print("\nYour Board:")
        print_board(board)
        gr, gc = get_guess()
        guesses += 1

        if (gr, gc) in hits:
            print("You already guessed this spot!")
            continue

        if (gr, gc) in ship_positions:
            print("HIT!")
            board[gr][gc] = "X"
            hits.add((gr, gc))
        else:
            print("MISS!")
            board[gr][gc] = "-"

    print("\nYOU WIN! All ships sunk!")
    print(f"Total guesses: {guesses}")
    print_board(board)

if __name__ == "__main__":
    game_loop()
