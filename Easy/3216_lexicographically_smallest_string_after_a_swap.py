# https://leetcode.com/problems/lexicographically-smallest-string-after-a-swap

class Solution:
    def getSmallestString(self, s: str) -> str:
        
        for idx in range(len(s) - 1):
            num, nxt = int(s[idx]), int(s[idx + 1])

            if num > nxt and (num + nxt) % 2 == 0:
                return s[:idx] + s[idx + 1] + s[idx] + s[idx + 2:]

        return s
