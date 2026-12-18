# https://leetcode.com/problems/move-zeroes

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        nxt = zero = 0

        for nxt in range(len(nums)):
            if nums[nxt] != 0:
                nums[nxt], nums[zero] = nums[zero], nums[nxt]
                zero += 1
