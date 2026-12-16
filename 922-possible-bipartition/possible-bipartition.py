from collections import deque
class Solution:
    def possibleBipartition(self, n: int, dislikes: list[list[int]]) -> bool:
        graph = {i + 1: [] for i in range(n)}
        colour = [0] * n
        for edge in dislikes:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])
        
        queue = deque()
        for node in range(1, n + 1):
        
            if colour[node - 1] == 0:
                queue.append(node)
                colour[node - 1] = 1
                while queue:
                    node = queue.popleft()   

                    clr = -colour[node - 1]
                    for v in graph[node]:
                        if colour[v - 1] == 0:
                            colour[v - 1] = clr
                            queue.append(v)
                        elif colour[v - 1] != clr:
                            return False
                            
        return True
