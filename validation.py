def validate(coins: list[int], amount: int) -> None:
    """Require a non-negative integer amount and a non-empty list of positive integer coins."""
    if not isinstance(amount, int) or amount < 0:
        raise ValueError("amount must be a non-negative integer")
    if not coins:
        raise ValueError("coins cannot be empty")
    if any(not isinstance(c, int) or c <= 0 for c in coins):
        raise ValueError("coins must be positive integers")
