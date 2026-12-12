class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        counter = 0

        def remove_island(row_i, col_i):
            if not (0 <= row_i < len(grid)) or \
                not (0 <= col_i < len(grid[0])) or \
                grid[row_i][col_i] == "0":
                return
            
            grid[row_i][col_i] = "0"
            remove_island(row_i + 1, col_i)
            remove_island(row_i - 1, col_i)
            remove_island(row_i, col_i + 1)
            remove_island(row_i, col_i - 1)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1":
                    remove_island(row, col)
                    counter += 1
        return counter
        
