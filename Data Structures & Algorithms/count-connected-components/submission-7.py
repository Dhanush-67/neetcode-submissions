class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        par = [i for i in range(n)]
        rank = [1] * n
        res = n

        def find(node):
            while node != par[node]:
                node = par[node]
                par[node] = par[par[node]]
            return node

        for start,end in edges:
            root1 = find(start)
            root2 = find(end)

            if root1 != root2:
                res -= 1
                if rank[root1] >= rank[root2]:
                    rank[root1] += rank[root2]
                    par[root2] = root1
                else:
                    rank[root2] += rank[root1]
                    par[root1] = root2

        return res

        