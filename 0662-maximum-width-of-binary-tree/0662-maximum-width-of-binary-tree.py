# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        if not root:
            return 0

        q = deque([(root, 0)])
        ans = 0

        while q:

            size = len(q)
            first = q[0][1]
            last = 0

            for _ in range(size):

                node, idx = q.popleft()

                idx -= first
                last = idx

                if node.left:
                    q.append((node.left, 2 * idx))

                if node.right:
                    q.append((node.right, 2 * idx + 1))

            ans = max(ans, last + 1)

        return ans