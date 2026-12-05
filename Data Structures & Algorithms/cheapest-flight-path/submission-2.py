class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        hashmap = {}
        res = float("inf")
        visit = set()

        for flight in flights:
            hashmap.setdefault(flight[0],[]).append([flight[1],flight[2]])

        def dfs(node, cost, count):
            nonlocal res
            if count > k+1:
                return
            if node in visit:
                return
            if cost >= res:
                return
            if node == dst:
                res = cost
                return
            visit.add(node)
            if node in hashmap:
                for path in hashmap[node]:
                    dfs(path[0],cost+path[1], count + 1)
            visit.remove(node)

        dfs(src,0,0)

        return res if res != float("inf") else -1
                
        