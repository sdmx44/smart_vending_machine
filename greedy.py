def make_change_greedy(coins: list[int], amount: int) -> tuple[list[int], int, bool]:
    used = []
    for c in sorted(coins, reverse=True):
        k, amount = divmod(amount, c)
        used += [c] * k
    if amount:
        return [], -1, False
    return used, len(used), True
