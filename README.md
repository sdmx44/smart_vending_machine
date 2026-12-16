# Smart Vending Machine

Change-making engine for smart vending machines. All amounts are integer piasters (100 piasters = 1 EGP).
Two algorithms solve the same problem: **Greedy** (`greedy.py`) and **Dynamic Programming** (`dp.py`, with coin reconstruction).

## Run
```bash
python main.py                 # simulation, counterexample, benchmark
python -m unittest -v          # edge-case tests
```
Python 3.10+, standard library only.

## Contract
Both engines require a non-negative integer `amount` and a non-empty list of positive integer coins.
Anything else raises `ValueError`; otherwise they return `(coins, count, True)` or `([], -1, False)` if exact change is impossible.

## Why Greedy fails
With coins `[10, 30, 40]` and change `60`, Greedy takes the largest coin first: `40 + 10 + 10` = **3 coins**.
The optimum is `30 + 30` = **2 coins**, which DP finds. Taking the largest coin is not always safe when the coin system is non-canonical.

## Complexity vs. measured runtime (6 default coins, N = 6)
| Algorithm | Time | Space | Optimal? |
|-----------|------|-------|----------|
| Greedy | O(N log N) (O(N) if pre-sorted) | O(1) extra, plus the coin list | Only for canonical coin systems |
| DP | O(Amount x N) | O(Amount) | Always |

Sample run of `main.py` (times vary by machine):

| Amount | Greedy (us) | DP (us) |
|-------:|------------:|--------:|
| 500 | 6.8 | 344.3 |
| 5,000 | 3.7 | 2,293.2 |
| 50,000 | 4.7 | 15,849.5 |
| 200,000 | 8.8 | 61,227.3 |

Greedy stays at a few microseconds because its work depends only on the number of coin types. DP grows linearly with the amount (400x the amount gives about 180x the time), as O(Amount x N) predicts. The cost of DP buys a guaranteed minimum.
