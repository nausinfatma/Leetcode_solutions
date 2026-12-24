# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDuplicateSubtrees(self, root: TreeNode | None) -> list[TreeNode | None]:
        from collections import defaultdict

        count = defaultdict(int)
        ans = []

        def dfs(node):
            if not node:
                return "#"

            left = dfs(node.left)
            right = dfs(node.right)

            serial = str(node.val) + "," + left + "," + right

            count[serial] += 1

            if count[serial] == 2:
                ans.append(node)

            return serial

        dfs(root)

        return ans