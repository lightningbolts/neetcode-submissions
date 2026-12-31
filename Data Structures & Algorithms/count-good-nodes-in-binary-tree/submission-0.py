# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def traverse(node, max_so_far):
            if node == None:
                return 0

            valid = 0
            if node.val >= max_so_far:
                max_so_far = max(node.val, max_so_far)
                valid += 1

            l = traverse(node.left, max_so_far)
            r = traverse(node.right, max_so_far)
            return l + r + valid
        
        return traverse(root, root.val)