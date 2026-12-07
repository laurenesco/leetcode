# https://leetcode.com/problems/max-number-of-k-sum-pairs

from collections import defaultdict

# Optimize using sorting and dropping the hash map

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        counts = defaultdict(int)
        ops = 0

        for num in nums:
            difference = k - num

            if counts[difference] > 0:
                counts[difference] -= 1
                ops += 1
            else:
                counts[num] += 1

        return ops
