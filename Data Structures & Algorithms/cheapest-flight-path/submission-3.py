class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        hashmap = {}
        res = float('inf')
        visit = set()
        track = {}

        for flight in flights:
            hashmap.setdefault(flight[0], []).append([flight[1], flight[2]])

        def dfs(node, cost, count):
            nonlocal res
            if count > k + 1 or cost >= res or node in visit:
                return
            
            if (node, count) in track and cost >= track[(node, count)]:
                return
            track[(node, count)] = cost

            if node == dst:
                res = cost
                return

            visit.add(node)
            if node in hashmap:
                for path in hashmap[node]:
                    dfs(path[0], cost + path[1], count + 1)
            visit.remove(node)

        dfs(src, 0, 0)

        return res if res != float('inf') else -1