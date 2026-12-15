"""
3. Longest Substring Without Repeating Characters

Given a string s, find the length of the longest substring without duplicate
characters.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        n = len(s)
        state = set()
        best = 0
        for right in range(n):
            if s[right] in state:
                while s[right] in state:
                    state.remove(s[left])
                    left += 1
            state.add(s[right])
            best = max(best, right - left + 1)
        return best
