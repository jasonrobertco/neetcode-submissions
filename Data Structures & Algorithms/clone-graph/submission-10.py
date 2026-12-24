"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        #dfs
        #mark it as visited
        #process it
        #call on neighbor
        #return node
        seen = dict()
        def dfs(mynode):
            newnode = Node(mynode.val)
            seen[mynode.val] = newnode
            for n in mynode.neighbors:
                if n.val in seen:
                    newnode.neighbors.append(seen[n.val])
                else:
                    newnode.neighbors.append(dfs(n))
            return newnode
        if node is None:
            return None
        return dfs(node)
        