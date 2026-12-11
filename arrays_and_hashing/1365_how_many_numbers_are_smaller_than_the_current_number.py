"""
Q2. How Many Numbers Are Smaller Than the Current Number

Given the array nums, for each nums[i] find out how many numbers in the array are smaller than it. That is, for each nums[i] you have to count the number of valid j's such that j != i and nums[j] < nums[i].
Return the answer in an array.
"""

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        ans = []
        sorted_nums = sorted(nums)
        hash_map = {}
        hash_map[sorted_nums[0]] = hash_map.get(sorted_nums[0],0)
        for i in range(1,len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i-1]:
                continue
            hash_map[sorted_nums[i]] = i
        
        for num in nums:
            ans.append(hash_map.get(num,0))
        return ans
        
            


