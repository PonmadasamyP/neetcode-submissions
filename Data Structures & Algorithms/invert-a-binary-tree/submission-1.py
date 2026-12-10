# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def f(root):
            if root is None:
                return
            f(root.left)
            f(root.right)
            if root.left and root.right:
                root.left,root.right=root.right,root.left
            elif root.left is not None and root.right is None:
                root.right=root.left
                root.left=None
            elif root.left is None and root.right is not None:
                root.left=root.right
                root.right=None
            return root
        return f(root)