"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #dfs fx
        def dfs(nei):
            if nei.val in newnodes:
                return newnodes[nei.val]
            newnode = Node(nei.val)
            newnodes[nei.val] = newnode
            for n in nei.neighbors:
                newnode.neighbors.append(dfs(n))
            return newnode
        #vars
        newnodes = dict()

        #check
        if not node:
            return None
        
        #create new head
        newhead = Node(node.val)
        newnodes[node.val] = newhead
        #create new nei nodes
        for nei in node.neighbors:
            newhead.neighbors.append(dfs(nei))

        return newhead
        

        