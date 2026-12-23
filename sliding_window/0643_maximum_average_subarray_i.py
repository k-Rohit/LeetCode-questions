"""
643. Maximum Average Subarray I

You are given an integer array nums consisting of n elements, and an integer k.

Find a contiguous subarray whose length is equal to k that has the maximum average
value and return this value. Any answer with a calculation error less than 10^-5 will
be accepted.
"""


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sum = 0
        j = 0
        while j < k:
            sum += nums[j]
            j += 1

        bestAvg = sum / k
        for j in range(k, len(nums)):
            sum += nums[j]
            sum -= nums[j - k]
            bestAvg = max(bestAvg, sum / k)
        return bestAvg
