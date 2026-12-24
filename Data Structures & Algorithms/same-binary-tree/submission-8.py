# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # BFS

        # Example: 
        # p = TreeNode(1), q = TreeNode(1)
        # q1 = [TreeNode(1)]
        # q2 = [TreeNode(1)]

        # 1. nodeP = q1.popleft() = TN(1), nodeQ = q2.popleft() = TN(1)
        # q1.append(TN(2)) -> q1:[TN(2)]
        # q1.append(TN(3)) -> q1:[TN(2), TN(3)]
        # q2.append(TN(2)) -> q2:[TN(2)]
        # q2.append(TN(3)) -> q2:[TN(2), TN(3)]

        # 2. nodeP = q1.popleft() = TN(2), nodeQ = q2.popleft() = TN(2)
        # q1.append(None) -> q1:[TN(3), None]
        # q1.append(None) -> q1:[TN(3), None, None]
        # q2.append(None) -> q2:[TN(3), None]
        # q2.append(None) -> q2:[TN(3), None, None]

        # 3. nodeP = q1.popleft() = TN(3), nodeQ = q2.popleft() = TN(3)
        # q1.append(None) -> q1:[None, None]
        # q1.append(None) -> q1:[None, None, None]
        # q2.append(None) -> q2:[None, None]
        # q2.append(None) -> q2:[None, None, None]

        # 4,5,6 all pop Nones -> q1 and q2 empty -> return True

        q1 = deque([p])
        q2 = deque([q])
        
        while q1 and q2:
            for _ in range(len(q1)):
                nodeP = q1.popleft()
                nodeQ = q2.popleft()

                if not nodeP and not nodeQ: continue
                if not nodeP or not nodeQ or nodeP.val != nodeQ.val: return False

                q1.append(nodeP.left)
                q1.append(nodeP.right)
                q2.append(nodeQ.left)
                q2.append(nodeQ.right)
        return True