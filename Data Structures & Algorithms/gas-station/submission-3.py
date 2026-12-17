class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int: 
        if sum(cost) > sum(gas):
            return -1

        # at each station i the change in gas balance
        # in order to reach (i + 1) can be represented 
        # as (gas[i] - cost[i])

        # suppose we start at "start" with an empty tank
        # and we run out of gas when trying to go from 
        # k to k+1

        # we do not test every station between start and k
        # cause when we reached each station we had a positive
        # tank balance, otherwise we would have stopped.
        # so strarting from node j (start <= j <= k) would
        # mean starting with empty tank, but previously we
        # "started" from an empty or bigger tank, so with an
        # empty one we will definately face the same failure
        
        # Therefore, none of the start, start + 1, start + 2, ..., k
        # could potentially be the correct starts

        # so we set new start = k + 1
        # and set tank to 0

        tank = 0
        start = 0
        for i in range(len(gas)):
            change = gas[i] - cost[i]

            if tank + change < 0:
                tank = 0
                start = i + 1
            else:
                tank += gas[i] - cost[i]
        return start