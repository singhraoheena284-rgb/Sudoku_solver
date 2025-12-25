# solver_main.py
from sudoku_class import SudokuPuzzle
from solver_algorithm import SudokuSolver

def get_user_puzzle():
    print("Enter the Sudoku puzzle (9 rows, space-separated)")
    print("Use 0 for empty cells:\n")

    grid = []
    for _ in range(9):
        row = list(map(int, input().split()))
        grid.append(row)

    return grid


def save_solution(grid, solved):
    with open("solutions.txt", "w") as f:
        if solved:
            for row in grid:
                f.write(" ".join(map(str, row)) + "\n")
        else:
            f.write("No solution exists for the given Sudoku puzzle.\n")


if __name__ == "__main__":
    print("\nSUDOKU SOLVER\n")

    user_grid = get_user_puzzle()
    puzzle = SudokuPuzzle(user_grid)

    if not puzzle.validate():
        print("Invalid Sudoku format!")
        exit()
    if not puzzle.is_valid_initial():
        print("Invalid Sudoku puzzle (rule violation).")
        exit()


    print("\nPUZZLE:")
    puzzle.display()

    solver = SudokuSolver(puzzle)
    solved = solver.solve()

    if solved:
        print("\nSOLUTION:")
        puzzle.display()
        save_solution(puzzle.grid, True)
    else:
        print("\nNo solution exists for the given puzzle.")
        save_solution([], False)

    print("\nSOLVING METRICS:")
    print(f"Time: {round(solver.end_time - solver.start_time, 2)} seconds")
    print(f"Cells Filled: {solver.tracker.filled}")
    print(f"Backtracking Steps: {solver.tracker.backtracks}")
    print("Difficulty: Medium")
