# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        maxSoFar = 0
        def traverse(root, count):
            if root == None:
                return count
            maxSoFar = max(traverse(root.left, count + 1), traverse(root.right, count + 1))
            return maxSoFar
        return traverse(root, 0)