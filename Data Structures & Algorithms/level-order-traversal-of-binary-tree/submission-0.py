# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        q = [[root]]
        result = [[root.val]]
        count = 0
        while q:
            nodes = q.pop(0)

            temp = []
            res = []
            for node in nodes:
                if node.left:
                    temp.append(node.left)
                    res.append(node.left.val)
                if node.right:
                    temp.append(node.right)
                    res.append(node.right.val)

            if len(temp) > 0:
                q.append(temp)
                result.append(res)

        return result

            