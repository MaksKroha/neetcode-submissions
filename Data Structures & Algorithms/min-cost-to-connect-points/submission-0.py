import heapq


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        for i in range(len(points)):
            points[i] = (points[i][0], points[i][1])

        def dist(p1, p2):
            return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

        graph = {}
        for i in range(len(points)):
            graph[points[i]] = []
            
            for j in range(len(points)):
                if i != j:
                    graph[points[i]].append((
                        dist(points[i], points[j]), 
                        points[j]
                    ))
            
        visited = {point: False for point in points}
        edges = [[0, points[0]]]
        
        result = 0
        while edges:
            distance, curr_node = heapq.heappop(edges)
            if visited[curr_node]:
                continue
            result += distance

            for adj_dist, adj_edge in graph[curr_node]:
                if not visited[adj_edge]:
                    heapq.heappush(edges, (adj_dist, adj_edge))
            visited[curr_node] = True
        return result
