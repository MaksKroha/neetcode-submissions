class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # we can track how many we can earn
        # by buying on the previous day and selling
        # on the current one
        # input is [1,3,4,0,4]
        # profits  [0,2,1,-4,4]
        # at each day we have a choice:
        # - if the profit by selling on that day 
        #   is negative we simply do not buy and sell
        # - if the profit is positive, we can maximize
        #   that profit by including the profit that 
        #   was gained on the (i-2)th day, cause we can't
        #   include profits that were gained by selling 
        #   the coin on the previous day.
        #   ... 1 1 1 0
        #   ... 1 2 3 4 5
        #               i
        #   on the day 'i' we can include the profit from
        #   the days from '0' to 'i-2'
        #   the max profit on day '3' includes in itself profit
        #   from the day 1, in case the profit on day '3', 
        #   exclusively, was negative it just copied the profit
        #   from day, in case the profit was positive, it was
        #   accumulated with max profit on day 1
        # 
        #   so we don't need to compare all maximum profits 
        #   from day '0' to day 'i-2', we simply have to compare
        #   max profits from days 'i-3' and 'i-2'
        # 
        # additional note, we actually can construct exclusive
        # profits array dynamically
        # if len(prices) == 1:
        #     return 0

        # max_profits = [0, 0, max(0, prices[1] - prices[0])]
        # for i in range(2, len(prices)):
        #     max_profits.append(
        #         max(max_profits[-2], max_profits[-3]) \
        #         + max(0, prices[i] - prices[i-1])
        #     )

        # return max(max_profits[-1], max_profits[-2])

        # That approach doesn't take into account
        # situations when we should keep the coin,
        # instead of selling

        # So the approach is not fully correct.


        # Let's now think about the problem in that way:
        # at each step we have a choice:
        # - if we do not have a coin:
        #   - buy the coin or keep moving without it
        # - if we have a coin:
        #   - sell the coin or keep it
        #   - if we sold it we must take cooldown
        # this can be visualized as a decision tree
        # 1-st level: we can either buy or cooldown
        # 2-nd level: 
        #   - if we bought we can sell or cooldown
        #   - if we cooldowned we can buy of cooldown

        # in order to know what is the maximum profit 
        # we need to select max between cooldown or buying
        # on the first day
        # then we would know what is the max profit 
        # on day 0, buy or not buy (i, state)

        # we can use caching, cause all pathes need
        # the same information, that is what is 
        # the max_profit of buying, selling on day i

        max_profits = {} # (i, state): max_profit

        def dfs(i, state):
            if i >= len(prices):
                return 0
            elif (i, state) in max_profits:
                return max_profits[(i, state)]
            
            if state: # if state is buying
                buy = dfs(i+1, False) - prices[i]
                cooldown = dfs(i+1, True)
                max_profits[(i, state)] = max(buy, cooldown)
            elif not state: # if we are in a selling state
                sell = dfs(i+2, True) + prices[i]
                cooldown = dfs(i+1, False)
                max_profits[(i, state)] = max(sell, cooldown)
            return max_profits[(i, state)]
        return dfs(0, True)





