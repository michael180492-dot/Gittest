"""Simple two-player Tic-Tac-Toe in the terminal."""

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def print_board(board):
    print()
    for r in range(3):
        print(" " + " | ".join(board[r * 3:r * 3 + 3]))
        if r < 2:
            print("---+---+---")
    print()


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
            return board[a]
    return None


def main():
    board = [str(i) for i in range(1, 10)]
    player = "X"

    for _ in range(9):
        print_board(board)
        while True:
            choice = input(f"Player {player}, choose a cell (1-9): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= 9 and board[int(choice) - 1] not in ("X", "O"):
                board[int(choice) - 1] = player
                break
            print("Invalid move, try again.")

        if winner(board):
            print_board(board)
            print(f"Player {player} wins!")
            return
        player = "O" if player == "X" else "X"

    print_board(board)
    print("It's a draw!")


if __name__ == "__main__":
    main()
