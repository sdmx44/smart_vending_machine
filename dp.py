import math

from validation import validate


def make_change_dp(coins: list[int], amount: int) -> tuple[list[int], int, bool]:
    validate(coins, amount)
    # dp[a] = minimum coins needed to make amount a (inf = not possible yet)
    dp = [math.inf] * (amount + 1)
    # coin_used[a] = the last coin of the best solution for a (used to rebuild it)
    coin_used = [-1] * (amount + 1)
    dp[0] = 0  # zero coins make amount 0

    # Build the table bottom-up: solve every smaller amount first
    for a in range(1, amount + 1):
        for c in coins:
            # Using coin c costs 1 + best answer for the remaining (a - c)
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
                coin_used[a] = c

    if dp[amount] == math.inf:
        return [], -1, False

    # Backtrack: take the recorded coin, then jump to the remaining amount
    used = []
    while amount > 0:
        used.append(coin_used[amount])
        amount -= coin_used[amount]
    return used, len(used), True
