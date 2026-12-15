# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def findDepth(self, root):
        if not root:
            return 0

        left = self.findDepth(root.left)
        right = self.findDepth(root.right)

        if abs(left - right) > 1:
            return -1001

        return 1 + max(left, right)

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if self.findDepth(root) >= 0:
            return True

        return False