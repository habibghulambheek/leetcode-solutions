from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        seen = set()
        n = len(isConnected)
        def bfs(node):
            nonlocal seen, n
            queue = deque()
            queue.append(node)
            seen.add(node)
            while queue:
                node = queue.popleft()
                for i in range(n):
                    if isConnected[node][i] != 0:
                        if i not in seen:
                            queue.append(i)
                            seen.add(i)

       
        provinces = 0
        for i in range(n):
                if i not in seen:
                    bfs(i)
                    provinces += 1 
        return provinces