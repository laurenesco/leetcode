# https://leetcode.com/problems/move-zeroes

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        ptr = zeroes = 0

        while ptr < len(nums):
            if nums[ptr] == 0:
                zeroes += 1
            else:
                nums[ptr-zeroes] = nums[ptr]
            ptr += 1

        nums[len(nums) - zeroes:] = [0] * zeroes
