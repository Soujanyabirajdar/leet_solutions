class Solution:
    def calcEquation(self, equations, values, queries):
        from collections import defaultdict

        graph = defaultdict(dict)

        # Build the graph
        for i, (a, b) in enumerate(equations):
            graph[a][b] = values[i]
            graph[b][a] = 1 / values[i]

        # DFS to find the division result
        def dfs(start, end, visited):
            if start not in graph or end not in graph:
                return -1.0

            if start == end:
                return 1.0

            visited.add(start)

            for neighbor, weight in graph[start].items():
                if neighbor not in visited:
                    result = dfs(neighbor, end, visited)

                    if result != -1.0:
                        return weight * result

            return -1.0

        # Process queries
        answers = []

        for a, b in queries:
            answers.append(dfs(a, b, set()))

        return answers