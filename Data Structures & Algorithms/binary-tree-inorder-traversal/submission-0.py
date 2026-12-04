# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        
        queue = []
        result = []
        curr = root
        while curr or queue:
            while curr:
                queue.append(curr)
                curr = curr.left

            curr = queue.pop()
            result.append(curr.val)
            curr = curr.right

        return result
