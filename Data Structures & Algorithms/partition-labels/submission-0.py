class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        hashmap = {}

        for i in range(len(s)):
            hashmap[s[i]] = i

        i = 0
        res = []
        cur = 0
        size = 0

        while i < len(s):
            size += 1
            if hashmap[s[i]] > cur:
                cur = hashmap[s[i]]
            if i == cur:
                res.append(size)
                size = 0
            i += 1

        return res