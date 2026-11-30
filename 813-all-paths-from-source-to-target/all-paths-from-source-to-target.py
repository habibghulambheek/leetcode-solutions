class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        paths = []
        n = len(graph)

        def dfs(i = 0, path = [], seen = set()):
            nonlocal paths
            path.append(i)     
            seen.add(i)       
            if i == n - 1:
                paths.append(path)
            
            for node in graph[i]:
                if node not in seen:
                    
                    print(i,node)
                    dfs(node, path.copy(), seen.copy())
        

        dfs()
        return paths