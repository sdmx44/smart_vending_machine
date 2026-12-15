import time

from dp import make_change_dp
from greedy import make_change_greedy

COINS = [25, 50, 100, 500, 1000, 2000]


def show(name, result):
    used, count, ok = result
    print(f"  {name:<7}: {count} coins {used}" if ok else f"  {name:<7}: impossible")


def timed_us(fn, coins, amount):
    t = time.perf_counter_ns()
    fn(coins, amount)
    return (time.perf_counter_ns() - t) / 1000


def main():
    price, paid = 1275, 2000
    change = paid - price
    print(f"1. Vending simulation: price={price}, paid={paid}, change={change} piasters")
    show("Greedy", make_change_greedy(COINS, change))
    show("DP", make_change_dp(COINS, change))

    cs, target = [10, 30, 40], 60
    print(f"\n2. Greedy failure proof: coins={cs}, change={target}")
    show("Greedy", make_change_greedy(cs, target))
    show("DP", make_change_dp(cs, target))

    print("\n3. Benchmark (default coins)")
    print(f"  {'Amount':>8} | {'Greedy (us)':>12} | {'DP (us)':>12}")
    for a in (500, 5_000, 50_000, 200_000):
        g = timed_us(make_change_greedy, COINS, a)
        d = timed_us(make_change_dp, COINS, a)
        print(f"  {a:>8} | {g:>12.1f} | {d:>12.1f}")


if __name__ == "__main__":
    main()
