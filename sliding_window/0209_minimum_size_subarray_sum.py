"""
209. Minimum Size Subarray Sum

Given an array of positive integers nums and a positive integer target, return the
minimal length of a subarray whose sum is greater than or equal to target. If there
is no such subarray, return 0 instead.
"""


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        subarraySum = 0
        minLength = float('inf')
        for right in range(len(nums)):
            subarraySum += nums[right]
            while subarraySum >= target:
                subarraySum -= nums[left]
                minLength = min(minLength, right - left + 1)
                left += 1
        return minLength if minLength != float('inf') else 0
