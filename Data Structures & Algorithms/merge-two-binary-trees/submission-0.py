# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


'''
- you are given to binary trees and you gotta merge them
- if two nodes overlap then sum both nodes and thats the new node
- if one is null and hte other isnt use the non null as the binary tree



'''


class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:

        if not root1:
            return root2
        if not root2:
            return root1

        newNode = TreeNode(root1.val + root2.val)
        newNode.left = self.mergeTrees(root1.left, root2.left)
        newNode.right = self.mergeTrees(root1.right, root2.right)
        return newNode
        

        