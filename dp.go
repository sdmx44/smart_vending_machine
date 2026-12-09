package main

import "math"

// MakeChangeDP returns the minimum-coin solution for making `amount` piasters
// using the given coin denominations (unlimited supply of each coin).
//
// Returns:
//   - the exact coins used (nil if no solution)
//   - the minimum number of coins
//   - whether an exact solution exists
//
// Time:  O(amount * len(coins))
// Space: O(amount)
func MakeChangeDP(coins []int, amount int) ([]int, int, bool) {
	// Edge cases
	if amount < 0 {
		return nil, 0, false
	}
	if amount == 0 {
		return []int{}, 0, true
	}

	// dp[a]       = minimum coins needed to make amount a
	// coinUsed[a] = the last coin chosen to reach amount a (0 = none)
	dp := make([]int, amount+1)
	coinUsed := make([]int, amount+1)

	// math.MaxInt32 marks "unreachable"; it's safe to add 1 without overflow
	for a := 1; a <= amount; a++ {
		dp[a] = math.MaxInt32
	}

	// Bottom-up fill
	for a := 1; a <= amount; a++ {
		for _, c := range coins {
			if c <= 0 || c > a {
				continue // ignore invalid or too-large coins
			}
			if dp[a-c] != math.MaxInt32 && dp[a-c]+1 < dp[a] {
				dp[a] = dp[a-c] + 1
				coinUsed[a] = c
			}
		}
	}

	// No exact change possible
	if dp[amount] == math.MaxInt32 {
		return nil, 0, false
	}

	// Reconstruct the exact coins by backtracking through coinUsed
	result := make([]int, 0, dp[amount])
	for a := amount; a > 0; a -= coinUsed[a] {
		result = append(result, coinUsed[a])
	}

	return result, dp[amount], true
}
