"""
560. Subarray Sum Equals K

Given an array of integers nums and an integer k, return the total number of
subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.
"""


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}
        running = 0
        count = 0
        for x in nums:
            running += x
            count = count + seen.get(running - k, 0)
            seen[running] = seen.get(running, 0) + 1
        return count
