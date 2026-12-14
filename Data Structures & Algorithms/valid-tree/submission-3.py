class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        
        visited = [False] * n
        graph = [[] for _ in range(n)]

        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        for i, node in enumerate(graph):
            print(f"node={i}  {node}")
        def dfs(i, parent):
            if visited[i]:
                return
            
            visited[i] = True
            for neighbor in graph[i]:
                if neighbor != parent:
                    dfs(neighbor, i)
        dfs(0, -1)
        return all(visited)