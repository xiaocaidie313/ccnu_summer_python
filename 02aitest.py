import random
import os

def init_board():
    board = [[0] * 4 for _ in range(4)]
    add_new_tile(board)
    add_new_tile(board)
    return board

def add_new_tile(board):
    empty = [(r, c) for r in range(4) for c in range(4) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 2 if random.random() < 0.9 else 4

def print_board(board):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=" * 29)
    print("         控制台 2048")
    print("=" * 29)
    print("  W/↑上  S/↓下  A/←左  D/→右  Q退出")
    print("-" * 29)
    for row in board:
        line = "|"
        for cell in row:
            line += f"{cell:^6}|" if cell else "      |"
        print(line)
    print("=" * 29)

def merge_left(row):
    """一行向左合并：去0 -> 合并相邻 -> 补0"""
    new = [x for x in row if x != 0]
    merged = []
    i = 0
    while i < len(new):
        if i + 1 < len(new) and new[i] == new[i + 1]:
            merged.append(new[i] * 2)
            i += 2
        else:
            merged.append(new[i])
            i += 1
    return merged + [0] * (4 - len(merged))

def move_left(board):
    return [merge_left(row) for row in board]

def move_right(board):
    return [merge_left(row[::-1])[::-1] for row in board]

def transpose(board):
    return [list(row) for row in zip(*board)]

def move_up(board):
    return transpose(move_left(transpose(board)))

def move_down(board):
    return transpose(move_right(transpose(board)))

def board_changed(old, new):
    return any(old[r][c] != new[r][c] for r in range(4) for c in range(4))

def check_win(board):
    return any(cell == 2048 for row in board for cell in row)

def check_lose(board):
    if any(cell == 0 for row in board for cell in row):
        return False
    for r in range(4):
        for c in range(4):
            if c < 3 and board[r][c] == board[r][c+1]: return False
            if r < 3 and board[r][c] == board[r+1][c]: return False
    return True

def main():
    board = init_board()
    while True:
        print_board(board)

        if check_win(board):
            print("🎉 你合成了 2048！")
            break
        if check_lose(board):
            print("💥 游戏结束，无路可走！")
            break

        cmd = input("操作: ").strip().lower()
        if cmd in ('q', 'quit'):
            print("已退出")
            break

        old = [row[:] for row in board]

        if   cmd in ('a', 'left'):  board = move_left(board)
        elif cmd in ('d', 'right'): board = move_right(board)
        elif cmd in ('w', 'up'):    board = move_up(board)
        elif cmd in ('s', 'down'):  board = move_down(board)
        else: continue

        if board_changed(old, board):
            add_new_tile(board)

if __name__ == "__main__":
    main()