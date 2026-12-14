# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.nodes = []

    
    def findNode(self, root, subRoot):
        if not root:
            return None
        elif root.val == subRoot.val:
            self.nodes.append(root)
        
        left = self.findNode(root.left, subRoot)
        if left:
            return left

        return self.findNode(root.right, subRoot)

        
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root or not subRoot:
            return True

        self.findNode(root, subRoot)

        def checkSubTree(root, subRoot):
            if not root and not subRoot:
                return True
            elif not root and subRoot or root and not subRoot or root.val != subRoot.val:
                return False
        
            return checkSubTree(root.left, subRoot.left) and checkSubTree(root.right, subRoot.right)

        while self.nodes:
            node = self.nodes.pop()

            if checkSubTree(node, subRoot):
                return True

        return False




