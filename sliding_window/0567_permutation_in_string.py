"""
567. Permutation in String

Given two strings s1 and s2, return true if s2 contains a permutation of s1, or
false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        string_list = list(s2)
        window_size = len(s1)
        left = 0
        found = False
        for right in range(len(s1) - 1, len(s2)):
            if right - left + 1 == window_size and sorted(s1) == sorted(
                "".join(string_list[left:right + 1])
            ):
                found = True
                return found
            left += 1
        return found
