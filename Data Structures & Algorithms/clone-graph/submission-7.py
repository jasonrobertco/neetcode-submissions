"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        def dfs(mynode):
            if mynode.val in newNodes:
                return newNodes[mynode.val]
            newNode = Node(mynode.val)
            newNodes[mynode.val] = newNode
            for nei in mynode.neighbors:
                newNode.neighbors.append(dfs(nei))
            return newNode
        newNodes = dict()
        if not node:
            return None
        head = Node(node.val)
        for nei in node.neighbors:
            head.neighbors.append(dfs(nei))
        return head