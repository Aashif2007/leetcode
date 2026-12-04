class Solution:
    def getAncestors(
        self, n: int, edges: list[list[int]]
    ) -> list[list[int]]:
        graph = [[] for _ in range(n)]
        ancestors = [set() for _ in range(n)]

        for start, end in edges:
            graph[start].append(end)

        for start in range(n):
            stack = graph[start][:]
            visited = set()

            while stack:
                node = stack.pop()

                if node in visited:
                    continue

                visited.add(node)
                ancestors[node].add(start)
                stack.extend(graph[node])

        return [sorted(group) for group in ancestors]