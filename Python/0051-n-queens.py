class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [["."] * n for _ in range(n)]
        columns = set()
        diagonals = set()
        anti_diagonals = set()
        solutions = []

        def backtrack(row: int) -> None:
            if row == n:
                solutions.append(["".join(line) for line in board])
                return

            for col in range(n):
                diagonal = row - col
                anti_diagonal = row + col

                if (
                    col in columns
                    or diagonal in diagonals
                    or anti_diagonal in anti_diagonals
                ):
                    continue

                columns.add(col)
                diagonals.add(diagonal)
                anti_diagonals.add(anti_diagonal)
                board[row][col] = "Q"

                backtrack(row + 1)

                board[row][col] = "."
                columns.remove(col)
                diagonals.remove(diagonal)
                anti_diagonals.remove(anti_diagonal)

        backtrack(0)
        return solutions
