# sudoku_class.py

class SudokuPuzzle:
    def __init__(self, grid):
        self.grid = grid

    # Check basic format (9x9 and values 0–9)
    def validate(self):
        if len(self.grid) != 9:
            return False

        for row in self.grid:
            if len(row) != 9:
                return False
            for num in row:
                if not (0 <= num <= 9):
                    return False

        return True

    # Check Sudoku rule violations BEFORE solving
    def is_valid_initial(self):
        # Check rows and columns
        for i in range(9):
            row_nums = [n for n in self.grid[i] if n != 0]
            if len(row_nums) != len(set(row_nums)):
                return False

            col_nums = [self.grid[r][i] for r in range(9) if self.grid[r][i] != 0]
            if len(col_nums) != len(set(col_nums)):
                return False

        # Check 3x3 boxes
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                nums = []
                for i in range(3):
                    for j in range(3):
                        val = self.grid[box_row + i][box_col + j]
                        if val != 0:
                            nums.append(val)
                if len(nums) != len(set(nums)):
                    return False

        return True

    # Find empty cell
    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] == 0:
                    return i, j
        return None

    # Display Sudoku grid
    def display(self):
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("------+-------+------")
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    print("|", end=" ")
                print(self.grid[i][j], end=" ")
            print()
