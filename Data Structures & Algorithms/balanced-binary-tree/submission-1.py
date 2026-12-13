# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def depthOfNode(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left = self.depthOfNode(root.left)
        right = self.depthOfNode(root.right)

        if abs(left - right) > 1:
            return float('-inf')

        return 1 + max(left, right)
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        return self.depthOfNode(root) >= 0