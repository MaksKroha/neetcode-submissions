class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = {}

        for from_i, to_i in tickets:
            if from_i in graph:
                graph[from_i].append(to_i)
            else:
                graph[from_i] = [to_i]

        for src in graph.keys():
            graph[src] = sorted(graph[src], reverse=True)

        res = []
        def dfs(node):
            if node in graph:
                while graph[node]:
                    next_node = graph[node].pop()
                    dfs(next_node)
            res.append(node)
        dfs("JFK")
        return res[::-1]


                    
