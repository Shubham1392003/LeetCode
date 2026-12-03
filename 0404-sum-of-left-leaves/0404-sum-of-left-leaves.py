# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        def dfs(node,flag):
            if node is None:
                return 0
            
            if node.left is None and node.right is None and flag:
                return node.val
            
            left_value = dfs(node.left,True)
            right_value = dfs(node.right,False)

            return left_value + right_value
        return dfs(root,False)
        