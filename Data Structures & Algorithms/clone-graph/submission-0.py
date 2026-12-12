"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
            
        nodes = {}

        def dfs(curr_node: Node):
            if curr_node.val in nodes:
                return
            
            nodes[curr_node.val] = Node(curr_node.val, curr_node.neighbors)
            for neighbor_node in curr_node.neighbors:
                dfs(neighbor_node)
        
        dfs(node)

        for new_node in nodes.values():
            new_neighbors = []
            for curr_neighbor in new_node.neighbors:
                new_neighbors.append(nodes[curr_neighbor.val])

            new_node.neighbors = new_neighbors
        return nodes[node.val]
