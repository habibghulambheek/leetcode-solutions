class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        safe = {}
        def dfs(i):
            nonlocal safe
            if i in safe:
                return safe[i]
            safe[i] = False
            for v in graph[i]:
                if dfs(v) == False:
                    return safe[i]
            safe[i] = True
            return safe[i]

        ans = []
        for i in range(len(graph)):
            if dfs(i):
                ans.append(i)
        return ans
                            
                            
