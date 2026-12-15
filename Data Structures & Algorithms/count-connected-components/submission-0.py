class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = [False] * n
        graph = [[] for _ in range(n)]

        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        def dfs(i):
            if visited[i]:
                return

            visited[i] = True

            for neighbor in graph[i]:
                dfs(neighbor)
        
        counter = 0
        for node in range(n):
            if not visited[node]:
                dfs(node)
                counter += 1

        return counter
