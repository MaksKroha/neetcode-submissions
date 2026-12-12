class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_area = 0

        def remove_island(row_i, col_i):
            area = 0
            if not (0 <= row_i < len(grid)) or \
                not (0 <= col_i < len(grid[0])) or \
                grid[row_i][col_i] == 0:
                return area
            
            area += 1
            grid[row_i][col_i] = 0

            area += remove_island(row_i + 1, col_i)
            area += remove_island(row_i - 1, col_i)
            area += remove_island(row_i, col_i + 1)
            area += remove_island(row_i, col_i - 1)
            return area

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    max_area = max(max_area, remove_island(row, col))
                    
        return max_area
        

        