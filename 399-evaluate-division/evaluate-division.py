class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)

        for (a, b) , val in zip(equations , values):
            graph[a][b] =  val
            graph[b][a] =  1/ val
        answers = []
        for query in queries:

            if (query[0] in graph.keys()) and (query[1] in graph.keys()):
                if query[0] == query[1]:
                    answers.append(1.0)
                    continue

                seen = set()
                stack = [(query[0],1)]
                seen.add(query[0])
                dest = query[1]
                Found = False

                while stack:
                    node, ans = stack.pop()
                    
                    for v in graph[node].keys():
                        if v not in seen:
                            if v == dest:
                                Found = True
                                answers.append(ans * (graph[node][v]))
                                break

                            stack.append((v, ans * (graph[node][v])))
                            seen.add(v)
                    if Found == True:
                        break
                if Found == False:
                    answers.append(-1)
            else:
                answers.append(-1)    
            
        return answers
        