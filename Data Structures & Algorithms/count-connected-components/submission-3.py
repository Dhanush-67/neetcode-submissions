class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = [{i} for i in range(n)]
        res = n

        for u, v in edges:
            i, j = -1, -1

            for index, component in enumerate(dsu):
                if u in component:
                    i = index
                if v in component:
                    j = index

            if i != j:
                first, second = max(i, j), min(i, j)
                temp = dsu.pop(first) | dsu.pop(second)
                dsu.append(temp)
                res -= 1

        return res

            

        