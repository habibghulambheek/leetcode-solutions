from collections import defaultdict, deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
            in_degrees = [0] * numCourses
            graph = defaultdict(list)
            for p in prerequisites: 
                graph[p[1]].append(p[0])
                in_degrees[p[0]] += 1
            
            queue = deque([i for i in range(numCourses) if in_degrees[i] == 0])
            ans = []
            while queue:
                node = queue.pop()
                ans.append(node)
                for nxt in graph[node]:
                    in_degrees[nxt] -= 1
                    if in_degrees[nxt] == 0:
                        queue.append(nxt)
            
            return ans if len(ans) == numCourses else []
