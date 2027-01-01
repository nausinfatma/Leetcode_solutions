class Solution:
    def constructArray(self, n: int, k: int) -> list[int]:
        answer = []

        left = 1
        right = n

        while left <= right:
            if k > 1:
                if k % 2 == 1:
                    answer.append(left)
                    left += 1
                else:
                    answer.append(right)
                    right -= 1

                k -= 1
            else:
                while left <= right:
                    answer.append(left)
                    left += 1
                break

        return answer