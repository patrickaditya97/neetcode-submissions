# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.max_len = 0

        def findLen(root):
            if not root:
                return 0

            left = findLen(root.left)
            right = findLen(root.right)

            self.max_len = max(self.max_len, left + right)

            return 1 + max(left, right)

        findLen(root)

        return self.max_len