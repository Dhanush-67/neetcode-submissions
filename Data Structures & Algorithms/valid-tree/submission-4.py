class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        hashmap = {}

        if len(edges) != n-1:
            return False

        for edge in edges:
            hashmap.setdefault(edge[0],set()).add(edge[1])
            hashmap.setdefault(edge[1],set()).add(edge[0])

        visited = set()

        track = deque()
        track.append(0)
        
        while track:
            node = track.popleft()
            if node in visited:
                return False
            visited.add(node)

            if node in hashmap:
                for edge in hashmap[node]:
                    if edge not in visited:
                        track.append(edge)

        return len(visited) == n


        
        