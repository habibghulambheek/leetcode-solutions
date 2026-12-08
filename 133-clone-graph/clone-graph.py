"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque
from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        
        clones = {node.val : Node(node.val)}
        queue  = deque([node])

        while queue:
            _node = queue.popleft()
            for v in _node.neighbors:
                if v.val not in clones.keys():
                    clones[v.val] = Node(v.val)
                    queue.append(v)
                clones[_node.val].neighbors.append(clones[v.val])
        return clones[1]
        # seen = set()
        # if not node:
        #     return None
        # copy_node = Node(node.val)            
        # def bfs(copy_node, node):            
        #     nonlocal seen
        #     queue = deque()
        #     queue.append((node, copy_node))
        #     seen.add(node.val)
            
        #     while queue:
        #         node, copy = queue.popleft()
        #         seen.add(node.val)
        #         print(copy.val)
        #         for v in node.neighbors:
        #             if v.val not in seen:
        #                 temp = Node(v.val)
        #                 copy.neighbors.append(temp)
        #                 temp.neighbors.append(copy)
        #                 queue.append((v, temp))
        #         print(copy.val)
        #         print(copy.neighbors[0].val, copy.neighbors[1].val)
                

        # bfs(copy_node,node)

        # return copy_node
