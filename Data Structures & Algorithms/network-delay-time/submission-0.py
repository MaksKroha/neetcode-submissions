from collections import deque


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = [[] for _ in range(n)]

        for time in times:
            graph[time[0] - 1].append((time[1] - 1, time[2]))
        
        queue = deque()
        queue.append(k - 1)

        # the distance from node k to each other
        # node is tracked using dist variable.
        # the distance from k node to itself is zero
        dist = [10**8] * n
        dist[k-1] = 0

        while queue:
            node = queue.popleft()

            # then each neighbor node is checked.
            # if the path from the current node to 
            # neighbor is smaller than the current
            # shortest path to that node, the shortest
            # distance is changed and therefore the neighbors 
            # of that node must be changed as well, that 
            # neighbor is added to the queue
            for el in graph[node]:
                # el[0] - node i
                # el[1] - time to traverse

                if dist[node] + el[1] < dist[el[0]]:

                    dist[el[0]] = dist[node] + el[1]
                    queue.append(el[0])
        
        return max(dist) if 10**8 not in dist else -1

