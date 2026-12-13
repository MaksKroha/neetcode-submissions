from collections import deque


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pac = [([False] * len(heights[0])) for _ in range(len(heights))]
        atl = [([False] * len(heights[0])) for _ in range(len(heights))]
        
        modifiers = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        pac_sources = [(0, i) for i in range(len(heights[0]))] + [(i, 0) for i in range(1, len(heights))]
        atl_sources = [(len(heights) - 1, i) for i in range(len(heights[0]))] + [(i, len(heights[0]) - 1) for i in range(0, len(heights) - 1)]

        queue = deque()        
        queue.extend(pac_sources)

        while queue:
            row, col = queue.popleft()
            if pac[row][col]:
                continue

            pac[row][col] = True

            for row_m, col_m in modifiers:
                if min(row + row_m, col + col_m) < 0 or \
                    row + row_m == len(heights) or \
                    col + col_m == len(heights[0]) or \
                    heights[row + row_m][col + col_m] < heights[row][col]:
                    continue
                queue.append((row + row_m, col + col_m))
        
        queue.extend(atl_sources)
        while queue:
            row, col = queue.popleft()
            if atl[row][col]:
                continue

            atl[row][col] = True

            for row_m, col_m in modifiers:
                if min(row + row_m, col + col_m) < 0 or \
                    row + row_m == len(heights) or \
                    col + col_m == len(heights[0]) or \
                    heights[row + row_m][col + col_m] < heights[row][col]:
                    continue
                queue.append((row + row_m, col + col_m))
        
        result = []
        for i in range(len(heights)):
            for j in range(len(heights[0])):
                if pac[i][j] and atl[i][j]:
                    result.append([i, j])
        return result