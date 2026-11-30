class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        paths = []
        n = len(graph)
        path = [0]

        def dfs(i = 0):
            nonlocal paths, path
              
         
            if i == n - 1:
                paths.append(path.copy())
            
            for node in graph[i]:                  
                path.append(node)
                dfs(node) 
                path.pop()

        dfs()
        return paths