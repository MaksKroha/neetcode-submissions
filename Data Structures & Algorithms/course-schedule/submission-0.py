from collections import deque


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        neighbors = [[] for i in range(numCourses)]
        degrees = [0] * numCourses

        for course, req in prerequisites:
            neighbors[req].append(course)
            degrees[course] += 1
        
        queue = deque()
        queue.extend([i for i, degree in enumerate(degrees) if degree == 0])

        while queue:
            node = queue.popleft()
            
            for neighbor in neighbors[node]:
                degrees[neighbor] -= 1

                if degrees[neighbor] == 0:
                    queue.append(neighbor)
        return max(degrees) == 0


