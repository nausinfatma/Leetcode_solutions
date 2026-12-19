class Solution:
    def findLongestChain(self, pairs: list[list[int]]) -> int:
        pairs.sort(key=lambda x: x[1])

        count = 0
        prev_end = float('-inf')

        for left, right in pairs:
            if left > prev_end:
                count += 1
                prev_end = right

        return count