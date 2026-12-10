class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        arr = [0]

        for i_n in range(1, amount + 1):
            min_coins = float('inf')

            for i_t in range(len(coins)):
                if coins[i_t] <= i_n:
                    min_coins = min(min_coins, arr[i_n - coins[i_t]] + 1)
            arr.append(min_coins)
        return arr[-1] if arr[-1] != float('inf') else -1