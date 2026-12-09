package main

import (
	"errors"
	"sort"
)

var (
	ErrNegativeAmount = errors.New("amount cannot be negative")
	ErrNoCoins        = errors.New("coin denominations cannot be empty")
	ErrImpossible     = errors.New("exact change cannot be formed with given coins")
)

// ChangeResult holds the coins selected and the total number of coins used.
type ChangeResult struct {
	Coins []int
	Count int
	Exact bool
}
// GreedyChange attempts to make change using the largest available coins first.
// Note: Greedy is fast, but it is NOT guaranteed to find the minimum coin count
// for all coin sets (for example, coins {1, 3, 4} with amount 6).
func GreedyChange(amount int, coins []int) (ChangeResult, error) {
	if amount < 0 {
		return ChangeResult{}, ErrNegativeAmount
	}
	if len(coins) == 0 {
		return ChangeResult{}, ErrNoCoins
	}
	if amount == 0 {
		return ChangeResult{
			Coins: []int{},
			Count: 0,
			Exact: true,
		}, nil
	}

	// Copy and sort denominations in descending order (largest first).
	sorted := make([]int, len(coins))
	copy(sorted, coins)

	// sort "sorted" form big to small
	sort.Slice(sorted, func(i, j int) bool {
		return sorted[i] > sorted[j]
	})

	remaining := amount
	used := make([]int, 0)


	// loop over the remaining value using avaliable coins
	for _, coin := range sorted {
		if coin <= 0 {
			continue
		}
		for remaining >= coin {
			used = append(used, coin)
			remaining -= coin
		}
		if remaining == 0 {
			break
		}
	}

	if remaining != 0 {
		return ChangeResult{
			Coins: used,
			Count: len(used),
			Exact: false,
		}, ErrImpossible
	}

	return ChangeResult{
		Coins: used,
		Count: len(used),
		Exact: true,
	}, nil
}

