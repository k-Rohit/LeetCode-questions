"""
904. Fruit Into Baskets

You are visiting a farm that has a single row of fruit trees arranged from left to
right. The trees are represented by an integer array fruits where fruits[i] is the
type of fruit the ith tree produces.

You want to collect as much fruit as possible. However, the owner has some strict
rules that you must follow:

    You only have two baskets, and each basket can only hold a single type of fruit.
    There is no limit on the amount of fruit each basket can hold.
    Starting from any tree of your choice, you must pick exactly one fruit from every
    tree (including the start tree) while moving to the right. The picked fruits must
    fit in one of your baskets.
    Once you reach a tree with fruit that cannot fit in your baskets, you must stop.

Given the integer array fruits, return the maximum number of fruits you can pick.
"""


class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        # find the longest stretch of numbers in a row that contains at most 2 different values.
        freq_dict = defaultdict(int)
        maxFreq = 0
        i = 0
        for j in range(len(fruits)):
            freq_dict[fruits[j]] += 1
            while len(freq_dict) > 2 and i < len(fruits):
                freq_dict[fruits[i]] -= 1
                if freq_dict[fruits[i]] == 0:
                    del freq_dict[fruits[i]]
                i = i + 1
            maxFreq = max(maxFreq, j - i + 1)
        return maxFreq
