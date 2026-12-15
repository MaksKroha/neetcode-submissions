class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        groups = [i for i in range(len(edges))]

        def get_group(i):
            while groups[i] != i:
                i = groups[i]
            return i

        for edge in edges:
            # print(f"BEFORE merging {groups}")
            a_group = get_group(edge[0] - 1)
            b_group = get_group(edge[1] - 1)
            if a_group == b_group:
                return edge
            
            if a_group < b_group:
                groups[b_group] = a_group
            else:
                groups[a_group] = b_group
            # print(f"AFTER merging {groups}")
        

