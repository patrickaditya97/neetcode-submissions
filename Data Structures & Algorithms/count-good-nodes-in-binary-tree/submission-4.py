# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def findNodes(node, maxVal, count):
            if not node:
                return count
            if node.val >= maxVal:
                count += 1
            count = findNodes(node.left, max(maxVal, node.val), count)
            count = findNodes(node.right, max(maxVal, node.val), count)
            return count

        return findNodes(root, float('-inf'), 0)