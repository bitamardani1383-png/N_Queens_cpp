"""حل مسئله‌ی N وزیر با روش عقب‌گرد (Backtracking)."""


def solve_n_queens(n=8):
    """همه‌ی جواب‌ها را برمی‌گرداند؛ در هر جواب، board[row] ستون وزیر آن سطر است."""
    solutions = []
    board = []
    columns = set()   # ستون‌های اشغال‌شده
    diag1 = set()     # قطرهایی که row - col ثابت دارند
    diag2 = set()     # قطرهایی که row + col ثابت دارند

    def place(row):
        if row == n:  # همه‌ی وزیرها چیده شدند
            solutions.append(board.copy())
            return
        for col in range(n):
            if col in columns or row - col in diag1 or row + col in diag2:
                continue  # این خانه تهدید می‌شود
            board.append(col)
            columns.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            place(row + 1)

            # عقب‌گرد: وزیر را برمی‌داریم و ستون بعدی را امتحان می‌کنیم
            board.pop()
            columns.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    place(0)
    return solutions


def print_board(solution):
    n = len(solution)
    for col in solution:
        print(" ".join("Q" if c == col else "." for c in range(n)))


if __name__ == "__main__":
    solutions = solve_n_queens(8)
    print(f"Total solutions: {len(solutions)}\n")
    print("First solution:")
    print_board(solutions[0])
