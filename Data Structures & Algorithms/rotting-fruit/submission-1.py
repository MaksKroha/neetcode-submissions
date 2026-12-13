from collections import deque


class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        modificators = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        
        fresh_count = 0
        rotten = []

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh_count += 1
                elif grid[row][col] == 2:
                    rotten.append((row, col))
        
        queue = deque()
        queue.extend(rotten)

        minutes = 0
        while queue:
            for _ in range(len(queue)):
                row, col = queue.popleft()

                for row_m, col_m in modificators:
                    if min(row + row_m, col + col_m) < 0 or \
                        row + row_m == len(grid) or \
                        col + col_m == len(grid[0]) or \
                        grid[row + row_m][col + col_m] != 1:
                        continue
                    
                    grid[row + row_m][col + col_m] = 2
                    fresh_count -= 1
                    queue.append((row + row_m, col + col_m))
            if queue:
                minutes += 1
        return -1 if fresh_count != 0 else minutes


                    