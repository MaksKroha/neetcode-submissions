class Solution:
    def solve(self, board: List[List[str]]) -> None:
        def dfs(row, col):
            if min(row, col) < 0 or \
                row == len(board) or \
                col == len(board[0]) or \
                board[row][col] != "O":
                return

            board[row][col] = "T"
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        for i in range(len(board[0])):
            dfs(0, i)
            dfs(len(board) - 1, i)
        
        for i in range(len(board)):
            dfs(i, 0)
            dfs(i, len(board[0]) - 1)
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                board[i][j] = "O" if board[i][j] == "T" else "X"
        
                    