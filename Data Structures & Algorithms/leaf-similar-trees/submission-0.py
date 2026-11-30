# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


'''
- read the values of each tree from left to right so inorder
- if both sequences are identical return true else return false
- the only thing you care about is that is both leaf nodes are identical

- traverse both trees if they have no children add to list check if both lists are equal to each other

'''

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:




        def dfs(node, arr):
            if not node:
                return
            if not node.left and not node.right:
                arr.append(node.val)
            dfs(node.left, arr)
            dfs(node.right, arr)

        a, b = [], []
        dfs(root1, a)
        dfs(root2, b)
        return a == b
        