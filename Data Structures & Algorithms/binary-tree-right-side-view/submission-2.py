# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        queue = deque([(0, root)])
        result = [root.val]
        prev = 0
        while queue:
            (level, node) = queue.popleft()
            if prev != level:
                result.append(node.val)
            if node.right:
                queue.append((level+1, node.right))
            if node.left:
                queue.append((level+1, node.left))

            prev = level

        return result
            
