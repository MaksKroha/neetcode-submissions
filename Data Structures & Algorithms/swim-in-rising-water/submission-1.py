import heapq


class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = [[False] * len(grid[0]) for _ in range(len(grid))]
        modifiers = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        t = 0
        heap = [(grid[0][0], (0, 0))]

        while heap:
            height, (i, j) = heapq.heappop(heap)
            t += max(0, height - t)
            
            if i == len(grid)-1 and j == len(grid[0])-1:
                return t
            
            for i_m, j_m in modifiers:
                i_new, j_new = i+i_m, j+j_m
                if min(i_new, j_new) < 0 or \
                    i_new == len(grid) or \
                    j_new == len(grid[0]) or \
                    visited[i_new][j_new]:
                    continue
                heapq.heappush(heap, (grid[i_new][j_new], (i_new, j_new)))
            visited[i][j] = True

            