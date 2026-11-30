# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


'''

- you are given a binary tree and integer targetSum
- return true if a path from root to leaf = targetSum else return false
- a root is any parent node of a leaf, a leaf is a node with no children

-- 
approach 

base case, recursive call and returnable

keep calling dfs on left and right subtrees until you reach a leaf node
beginning at leaf, bring the value up to parent
keep returning the value up until you reach targetSum 
if that case happens return True 
return False at the very end 


'''


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        def dfs(node, curSum):
            if not node:
                return False

            curSum += node.val
            if not node.left and not node.right:
                return curSum == targetSum

            return (dfs(node.left, curSum) or
            dfs(node.right, curSum))

        return dfs(root, 0)
        