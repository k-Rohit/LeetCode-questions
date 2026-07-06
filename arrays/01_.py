"""
You have a set of integers s, which originally contains all the numbers from 1 to n. Unfortunately, due to some error, one of the numbers in s got duplicated to another number in the set, which results in repetition of one number and loss of another number.
You are given an integer array nums representing the data status of this set after the error.
Find the number that occurs twice and the number that is missing and return them in the form of an array.
"""

class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        hash_map = {}
        for num in nums:
            hash_map[num] = hash_map.get(num, 0) + 1
        
        missing = 0
        repeating = 0
        
        for i in range(1, len(nums) + 1):
            if hash_map.get(i, 0) == 0:
                missing = i
            elif hash_map.get(i) == 2:
                repeating = i
        
        return [repeating, missing]