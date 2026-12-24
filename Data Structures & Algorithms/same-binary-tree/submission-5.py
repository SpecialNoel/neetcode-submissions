# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Iterative DFS

        # Example: 
        # p = TreeNode(1), q = TreeNode(1)
        # stack = [(TreeNode(1), TreeNode(1))]

        # 1. stack.pop() = (TreeNode(1), TreeNode(1))
        # p.val = q.val -> stack = [(TreeNode(2),TreeNode(2)), (TreeNode(3),TreeNode(3))]

        # 2. stack.pop() = (TreeNode(3), TreeNode(3))
        # p.val = q.val -> stack = [(TreeNode(2),TreeNode(2)), (None, None)]

        # 3. stack.pop() = (None, None)
        # not p and not q -> continue

        # 4. stack.pop() = (TreeNode(2), TreeNode(2))
        # p.val = q.val -> stack = [(None, None)]

        # 5 stack.pop() (None, None)
        # not p and not q -> continue

        # stack is empty -> return True

        stack = [(p, q)]
        while stack:
            node1, node2 = stack.pop()
            if not node1 and not node2:
                continue
            if not node1 or not node2 or node1.val != node2.val:
                return False
            stack.append((node1.left, node2.left))
            stack.append((node1.right, node2.right))
        return True
