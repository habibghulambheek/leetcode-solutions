from collections import deque
class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        def reverse(clr):
            return 1 if clr == 2 else 2
        
        n = len(graph)
        colour = {key: 0 for key in range(n)}
        stack = list(colour.keys())
        queue = deque()
        while stack:
            node = stack.pop()
            if colour[node] == 0:
                queue.append(node)
                colour[node] = 1
                while queue:
                    node = queue.popleft()   

                    clr = reverse(colour[node])
                    for v in graph[node]:
                        if colour[v] == 0:
                            colour[v] = clr
                            queue.append(v)
                        elif colour[v] != clr:
                            return False
                            
        return True