from collections import deque
class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        seen = set()
        
        def bfs():
            nonlocal seen
            queue = deque()
            queue.append(0)
            seen.add(0)
            while queue:
                node = queue.pop()
                for key in rooms[node]:
                    if key not in seen:
                        queue.append(key)
                        seen.add(key)

        bfs()
        return len(seen) == len(rooms)