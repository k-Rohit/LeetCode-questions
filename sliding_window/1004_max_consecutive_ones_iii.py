"""
1004. Max Consecutive Ones III

Given a binary array nums and an integer k, return the maximum number of consecutive
1's in the array if you can flip at most k 0's.
"""


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i = 0
        maxLen = 0
        for j in range(0, len(nums)):
            if nums[j] == 0:
                k -= 1
            while k < 0:
                if nums[i] == 0:
                    k += 1
                i = i + 1
            maxLen = max(maxLen, j - i + 1)
        return maxLen
