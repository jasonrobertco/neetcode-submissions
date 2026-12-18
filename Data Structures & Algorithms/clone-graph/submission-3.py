"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from collections import deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        newnodes = {}

        def dfs(nei):
            # FIX 1: Handle an empty graph
            if nei is None:
                return None

            # FIX 2: If already cloned, return the existing clone
            if nei.val in newnodes:
                return newnodes[nei.val]

            newnode = Node(nei.val, [])

            # FIX 3: Store the clone BEFORE exploring neighbors
            newnodes[nei.val] = newnode

            for n in nei.neighbors:
                # FIX 4: Modify the NEW node, not the original
                newnode.neighbors.append(dfs(n))

            # FIX 5: Return inside the DFS function
            return newnode

        # FIX 6: Let DFS handle the starting node too
        return dfs(node)# class Solution:
#     def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
#         #since we're doing graphs heres my strat
#         #see. agrpah with classes of nodes
#         #dfs or vfs
#         #since were doing htewhole grpah we need to figure otu its neightbors to clone it
#         #we're making a deep codpy so it needs to makeits own meeor

#         #lets start at he head ie old 1 lets make a new head new 1
#         #lets look at old 1s neigb 1 and 2 doesnt say which direciton
#         #go to 2 sicne its the onyl neighbor and we look at the old vs new 2
#         #we are at the new 2 and look at htneightbors old 1 and old 2
#         #then we need to see that 1 already exists somehow
#         #for eas acess maybe a set given no duplcate vlaues
#         #we need to link this new 2 to old 1 
#         #then 3 exists so we moe onto 3 and do the same
#         #recirsion? i'm thinking dfs
#     #not sure if i sohld mea a new def functon here
    
#         def dfs(nei):
#                 #how do i access node neighbor
#                 #ok simplify mark as visited and then call dfs on enighbirs
#                 #to mark as visited carasoet ea new node
#                 #dfs i call i ton the neighbor right so it lareayd has the value
#                 #n.val
#                 newnode = Node(nei.val, []) #empty for now call dfs recursively
#                 for n in nei.neighbors: #look up in table else dfs
#                     if newnodes[n]: #if it exists add it as a neighbor
#                         nei.neighbors.append(newnodes[n])
#                     else: #else call dfs on the next one then apend it
#                         nei.neighbors.append(dfs(n))
#                     #look up int he dict
#                 #val can be directed copied
#                 #neighbors need to be new copies ie evyerhting that cam before it refernc ehte dict
#         return newnode  #probabaly a new node

#         #look at the head and then dfs its neighbors

#         newnodes = dict() #to assign key value adj lsit ormum memory
#         #need a q to go thru
#         #do i need to build an adjacnecy lsit?
#         # i lowk dont need a q right or do i 
#         #q = deque()
#         #q.append(node)

#         #while q:
#         newnodes[node.val] = Node(node.val, [])
#         for n in node.neighbors: #
#             newnodes[node.val].neighbors.append(dfs(n))
#         return newnodes[node.val] #return the head of the new node
#             #Node(node.val, node.neighbors)#constucot ris value and neighbors so it migh tbe s
#             #do i hav eto assign it to soemthing?
#             #make a new node now hwer eto store it
#             #now need tocall again on its neightbors how
#             #neihgbors is a list
#             #for n in node.neighbors:
#             #    dfs(neighbor)
#         #fuck i think i need ot dfs but idk how 
    


