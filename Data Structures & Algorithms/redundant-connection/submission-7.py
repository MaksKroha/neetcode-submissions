class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        graph = [[] for _ in range(len(edges))]

        for edge in edges:
            graph[edge[0] - 1].append(edge[1] - 1)
            graph[edge[1] - 1].append(edge[0] - 1)
        visited = [False] * len(edges)

        cycle_nodes = set()
        start_cycle = -1
        
        def dfs(i, parent):
            print(f"from {parent + 1} to {i + 1}")
            nonlocal start_cycle
            if visited[i]:
                start_cycle = i
                return True

            visited[i] = True
            for neighbor in graph[i]:
                if neighbor != parent:
                    if dfs(neighbor, i):
                        if start_cycle != -1:
                            cycle_nodes.add(i)
                        if i == start_cycle:
                            start_cycle = -1
                        return True
            return False            

        dfs(0, -1)
        for edge in edges[::-1]:
            if (edge[0] - 1) in cycle_nodes and \
                (edge[1] - 1) in cycle_nodes:
                return edge


        

