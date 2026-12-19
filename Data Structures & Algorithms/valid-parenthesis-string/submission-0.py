class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}
        def dfs(index,count):
            if (index,count) in memo:
                return memo[(index,count)]
            if count < 0:
                memo[(index,count)] = False
                return False
            if index >= len(s):
                if count == 0:
                    memo[(index,count)] = True
                    return True
                memo[(index,count)] = False
                return False
            if s[index] == '(':
                memo[(index,count)] = dfs(index+1,count+1)
                return memo[(index,count)]
            elif s[index] == ')':
                memo[(index,count)] = dfs(index+1,count-1)
                return memo[(index,count)]
            else:
                memo[(index,count)] = dfs(index+1,count+1) or dfs(index+1,count-1) or dfs(index+1,count)
                return memo[(index,count)]

        return dfs(0,0)