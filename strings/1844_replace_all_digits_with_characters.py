"""
1844. Replace All Digits with Characters

You are given a 0-indexed string s that has lowercase English letters in its even
indices and digits in its odd indices.

There is a function shift(c, x), where c is a character and x is a digit, that
returns the xth character after c.

    For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.

For every odd index i, you want to replace the digit s[i] with the result of the
shift(s[i-1], s[i]) operation.

Return s after replacing all digits. It is guaranteed that shift(s[i-1], s[i]) will
never exceed 'z'.
"""


class Solution:
    def shift(self, c, x):
        number = ord(c)
        return chr(number + x)

    def replaceDigits(self, s: str) -> str:
        answer = []
        answer.append(s[0])
        for i in range(1, len(s)):
            if i % 2 == 1:
                answer.append(self.shift(s[i - 1], int(s[i])))
            elif i % 2 == 0:
                answer.append(s[i])
        return "".join(answer)
