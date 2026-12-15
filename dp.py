import math


def make_change_dp(coins: list[int], amount: int) -> tuple[list[int], int, bool]:
    dp = [math.inf] * (amount + 1)
    coin_used = [-1] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
                coin_used[a] = c
    if dp[amount] == math.inf:
        return [], -1, False
    used = []
    while amount > 0:
        used.append(coin_used[amount])
        amount -= coin_used[amount]
    return used, len(used), True
