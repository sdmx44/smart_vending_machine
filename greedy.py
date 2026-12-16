from validation import validate


def make_change_greedy(coins: list[int], amount: int) -> tuple[list[int], int, bool]:
    validate(coins, amount)
    used = []
    # Try the biggest coin first
    for c in sorted(coins, reverse=True):
        # k = how many coins of value c fit, amount = what is left over
        k, amount = divmod(amount, c)
        used += [c] * k
    # Leftover after all coins -> exact change is impossible
    if amount:
        return [], -1, False
    return used, len(used), True
