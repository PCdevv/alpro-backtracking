def print_solution(board, N, solution_count):
    print(f"Solution {solution_count}:")
    for row in board:
        print(" ".join("Q" if col else "." for col in row))
    print()


def is_safe(board, row, col, N):
    for i in range(col):
        if board[row][i]:
            return False

    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j]:
            return False

    for i, j in zip(range(row, N), range(col, -1, -1)):
        if board[i][j]:
            return False
    return True


def solve_n_queen(board, col, N, solution_count):
    if col >= N:
        solution_count[0] += 1
        print_solution(board, N, solution_count[0])
        return True

    res = False
    for i in range(N):
        if is_safe(board, i, col, N):
            board[i][col] = 1
            res = solve_n_queen(board, col + 1, N, solution_count) or res
            board[i][col] = 0

    return res


def solve():
    N = int(input("Massukan ukuran papan (N): "))
    board = [[0 for _ in range(N)] for _ in range(N)]
    solution_count = [0]
    if not solve_n_queen(board, 0, N, solution_count):
        print("Tidak ada solusi.")


solve()
