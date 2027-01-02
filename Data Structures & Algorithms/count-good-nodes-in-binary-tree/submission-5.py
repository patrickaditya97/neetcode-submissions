# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        count = 0

        def findNodes(root, maxVal):
            nonlocal count

            if not root:
                return count

            if maxVal <= root.val:
                count += 1

            findNodes(root.left, max(maxVal, root.val))
            findNodes(root.right, max(maxVal, root.val))

            return count

        return findNodes(root, float('-inf'))