# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root == None:
            return True
        
        if root.left == None and root.right == None:
            return True
    
        l = self.helper(root.left, -1000000000, root.val)
        r = self.helper(root.right, root.val, 1000000000)
        return l and r

    def helper(self, root, min_so_far, max_so_far):
        if root == None:
            return True

        if min_so_far < root.val < max_so_far:
            l = self.helper(root.left, min_so_far, root.val)
            r = self.helper(root.right, root.val, max_so_far)
            return (l and r)
        else:
            return False