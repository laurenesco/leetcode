# https://leetcode.com/problems/find-the-highest-altitude

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        highest = current = 0

        for difference in gain:
            current = current + difference
            highest = max(highest, current)

        return highest
