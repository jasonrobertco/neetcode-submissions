"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #need to make a deep copy
        newnodes = dict()
        def dfs(mynode):
            newnode = Node(mynode.val)
            newnodes[mynode.val] = newnode
            #mynode.neighbors
            for nei in mynode.neighbors:
                if nei.val in newnodes:
                    newnode.neighbors.append(newnodes[nei.val])
                else:
                    newnode.neighbors.append(dfs(nei))
            return newnode
        if node is None:
            return None
        return dfs(node)



        