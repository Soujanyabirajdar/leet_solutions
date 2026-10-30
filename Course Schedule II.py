from collections import deque
from typing import List

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        # Build the graph
        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1

        # Add courses with no prerequisites
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        order = []

        # Topological sorting using BFS
        while queue:
            course = queue.popleft()
            order.append(course)

            for neighbor in adj[course]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Check whether all courses can be completed
        if len(order) == numCourses:
            return order

        return []