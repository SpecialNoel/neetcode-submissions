# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def goodNodes(root, currentMax):
            currentNodeRes = 1 if root.val >= currentMax else 0
            currentMax = max(currentMax, root.val)

            if not root.left and not root.right:
                return currentNodeRes
            if root.left and root.right:
                return currentNodeRes + goodNodes(root.left, currentMax) + goodNodes(root.right, currentMax)
            if root.left:
                return currentNodeRes + goodNodes(root.left, currentMax)
            if root.right:
                return currentNodeRes + goodNodes(root.right, currentMax)
            return 0

        currentMax = float("-inf")
        return goodNodes(root, currentMax)
