from collections import defaultdict
import heapq
class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
            in_degrees = {i:0 for i in range(numCourses)}
            graph = defaultdict(list)
            for p in prerequisites: 
                graph[p[1]].append(p[0])
                in_degrees[p[0]] += 1
            # print(in_degrees, graph)
            def make_list(degrees):
                l = []
                for d in degrees.items():
                    l.append((d[1], d[0]))
                return l

            queue = make_list(in_degrees) 
            heapq.heapify(queue)
            ans = []
            while queue:
                degree, node = heapq.heappop(queue)
                if degree != 0:
                    return []
                ans.append(node)
                for v in graph[node]:
                    in_degrees[v] -= 1

                del in_degrees[node]
                queue = make_list(in_degrees) 
                heapq.heapify(queue)

            return ans
                
