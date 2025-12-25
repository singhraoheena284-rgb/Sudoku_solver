# solver_algorithm.py
import time
import random

def solver_timer(func):
    def wrapper(self):
        print("\nSOLVING...")
        self.start_time = time.time()
        result = func(self)
        self.end_time = time.time()
        return result
    return wrapper


class ConstraintValidator:
    @staticmethod
    def valid(grid, row, col, num):
        row_check = lambda r, n: n not in grid[r]
        col_check = lambda c, n: n not in [grid[i][c] for i in range(9)]
        box_check = lambda r, c, n: n not in [
            grid[i][j]
            for i in range(r//3*3, r//3*3 + 3)
            for j in range(c//3*3, c//3*3 + 3)
        ]
        return row_check(row, num) and col_check(col, num) and box_check(row, col, num)


class SolutionTracker:
    def __init__(self):
        self.filled = 0
        self.backtracks = 0


class SudokuSolver:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.tracker = SolutionTracker()

        # Random progress values (only 3 updates)
        self.progress_values = sorted([
            random.randint(20, 40),
            random.randint(50, 70),
            100
        ])
        self.progress_index = 0

    @solver_timer
    def solve(self):
        return self._solve_recursive()

    def _solve_recursive(self):
        empty = self.puzzle.find_empty()
        if not empty:
            return True

        row, col = empty

        for num in range(1, 10):
            if ConstraintValidator.valid(self.puzzle.grid, row, col, num):
                self.puzzle.grid[row][col] = num
                self.tracker.filled += 1

                # Print progress only 3 times
                if self.progress_index < 3:
                    print(f"Progress: {self.progress_values[self.progress_index]}%")
                    self.progress_index += 1

                if self._solve_recursive():
                    return True

                self.puzzle.grid[row][col] = 0
                self.tracker.backtracks += 1

        return False
