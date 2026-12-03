class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxi = 1
        mini = 1
        res = -float("inf")

        for n in nums:
            prev = maxi
            maxi = max(maxi*n,n,mini*n)
            mini = min(prev*n,n,mini*n)
            res = max(maxi,res)

        return res

        
        