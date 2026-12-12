from collections import defaultdict

class Solution:
    def calcEquation(self, equations, values, queries):
        graph = defaultdict(dict)
        for (a, b), val in zip(equations, values):
            graph[a][b] = val
            graph[b][a] = 1 / val

        def search(src, dst):
            if src not in graph or dst not in graph:
                return -1.0
            stack, seen = [(src, 1.0)], {src}
            while stack:
                node, prod = stack.pop()
                if node == dst:
                    return prod
                for nb, w in graph[node].items():
                    if nb not in seen:
                        seen.add(nb)
                        stack.append((nb, prod * w))
            return -1.0

        return [search(c, d) for c, d in queries]