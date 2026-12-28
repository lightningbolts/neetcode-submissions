# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:    
        return self.helper(root, -1000000000, 1000000000)

    def helper(self, root, min_so_far, max_so_far):
        if root == None:
            return True

        # if min_so_far < root.val < max_so_far:
        #     l = self.helper(root.left, min_so_far, root.val)
        #     r = self.helper(root.right, root.val, max_so_far)
        #     return l and r
        
        return min_so_far < root.val < max_so_far and self.helper(root.left, min_so_far, root.val) and self.helper(root.right, root.val, max_so_far)
        # return False