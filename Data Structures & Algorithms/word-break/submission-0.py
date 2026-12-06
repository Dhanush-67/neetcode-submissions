class Solution:
    def __init__(self):
        self.memo = {}
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        if s in self.memo:
            return self.memo[s]
        for word in wordDict:
            if len(word) <= len(s) and word in s[:len(word)]:
                if len(s) == len(word):
                    self.memo[s] = True
                    return True
                if self.wordBreak(s[len(word):],wordDict):
                    self.memo[s] =True
                    return True

        self.memo[s] = False
        return False