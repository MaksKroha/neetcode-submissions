class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # at each step we have a choice:
        # - include the current element
        # - exclude the current element and shift index 'i'

        # that can be visualized as a decision tree,
        # the maximum depth is a target amount,
        # each node creates 2 other nodes,
        # so time complexity would be 2^a

        # we can using caching, each node has
        # state: the sum so far and the currently 
        # viewing element, that state can be cached.
        # example
        # 1 -> 1-> 3 -> ...
        # 2 -> 3 -> ...
        # the number of distinct paths starting at 3
        # are identical in both cases

        visited = {}

        def dfs(i, curr_sum):
            if i == len(coins):
                return 0
            elif curr_sum == amount:
                return 1
            elif curr_sum > amount:
                return 0
            elif (i, curr_sum) in visited:
                return visited[(i, curr_sum)]
            
            include = dfs(i, curr_sum + coins[i])
            exclude = dfs(i+1, curr_sum)

            visited[(i, curr_sum)] = include + exclude
            return visited[(i, curr_sum)]
        return dfs(0, 0)
