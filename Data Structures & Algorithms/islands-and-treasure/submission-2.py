from collections import deque


class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        MAX_VAL = 2147483647
        modificators = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        treasures = []
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    treasures.append((row, col))
        
        queue = deque()
        queue.extend(treasures)

        dist = 0
        while queue:
            for _ in range(len(queue)):
                c_row, c_col = queue.popleft()
                
                grid[c_row][c_col] = dist
                
                for row_m, col_m in modificators:
                    if min((c_row + row_m), (c_col + col_m)) < 0 or \
                        c_row + row_m == len(grid) or \
                        c_col + col_m == len(grid[0]) or \
                        grid[c_row + row_m][c_col + col_m] != MAX_VAL:
                        continue

                    queue.append((c_row + row_m, c_col + col_m))
                    grid[c_row + row_m][c_col + col_m] = dist + 1
                    
            dist += 1
        
        






            