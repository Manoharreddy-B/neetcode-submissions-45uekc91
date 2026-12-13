# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        # check sub tree balance
        # left and right within 1 height 
        # if all subtrees balanced then complete bt is balanced
        # else false

        balancedFlag = True
        def subTreeBalanced(root):
            nonlocal balancedFlag
            if not root:
                return 0
 
            left_len = subTreeBalanced(root.left)
            right_len = subTreeBalanced(root.right)

            if abs(left_len - right_len) > 1:
                balancedFlag = False  
            
            return 1 + max(left_len, right_len)

        subTreeBalanced(root)

        return balancedFlag

























        # balancedFlag = True
        # def calLength(root):
        #     nonlocal balancedFlag
        #     if not root:
        #         return 0 

        #     left_length = calLength(root.left)
        #     right_length = calLength(root.right)  

        #     if abs(left_length - right_length) > 1:
        #         balancedFlag = False

        #     return max(1 + left_length, 1 + right_length)
        # calLength(root)
        # return balancedFlag

    