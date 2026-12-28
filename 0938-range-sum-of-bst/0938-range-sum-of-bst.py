# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if root:
            left, right = 0, 0
            if root.left: left = self.rangeSumBST(root.left, low, high)
            if root.right: right = self.rangeSumBST(root.right, low, high)
            if root.val >= low and root.val <= high:
                return root.val + left + right
            else:
                return 0 + left + right

        
