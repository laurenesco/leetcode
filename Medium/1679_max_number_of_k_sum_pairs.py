# https://leetcode.com/problems/max-number-of-k-sum-pairs

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        i = ops = 0

        while i < len(nums) - 1:
            j = i + 1

            if nums[i] > 0 and nums[i] < k:

                while j < len(nums):

                    if nums[j] > 0 and nums[j] < k:

                        if nums[i] + nums[j] == k:
                            nums[i] = nums[j] = 0
                            ops += 1
                            continue

                    j += 1
            i += 1

        return ops
