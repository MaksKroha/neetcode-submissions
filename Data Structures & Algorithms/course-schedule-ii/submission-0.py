from collections import deque 


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        edges = [[] for _ in range(numCourses)]
        indegrees = [0] * numCourses

        for a, b in prerequisites:
            edges[b].append(a)
            indegrees[a] += 1

        queue = deque()
        queue.extend([i for i, degree in enumerate(indegrees) if degree == 0])

        result = []
        while queue:
            course = queue.popleft()
            result.append(course)

            for edge in edges[course]:
                indegrees[edge] -= 1

                if indegrees[edge] == 0:
                    queue.append(edge)
        return result if max(indegrees) == 0 else []
