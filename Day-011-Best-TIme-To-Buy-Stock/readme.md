# Day 011: Best Time to Buy and Sell Stock

Link: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
Difficulty: Easy

## Question
You are given a list prices, where prices[i] is the price of a stock on day i. You can buy on one day and sell on a later day. Return the maximum profit. If no profit is possible, return 0.

Examples:
- [7, 1, 5, 3, 6, 4] gives 5 (buy at 1, sell at 6)
- [7, 6, 4, 3, 1] gives 0
- [2, 4, 1] gives 2

## Approach 1: Brute force
For every buy day, check every later sell day and keep the best profit.
This checks about n * n / 2 pairs.

## Approach 2: One pass
1. Keep min_price, the lowest price seen so far.
2. For each price, the best profit if we sell today is price - min_price.
3. Update best if this profit is bigger.
4. Update min_price if today's price is lower.

We never need old prices again, only the lowest one so far.

## Speed Test (10,000 prices)
- Approach 1: (add your time here)
- Approach 2: (add your time here)

## Complexity
- Approach 1: Time O(n^2), Space O(1)
- Approach 2: Time O(n), Space O(1)

## What I Learned
- Buy must come before sell, so for each day we only care about the lowest price before it
- Keeping one variable (min so far) removes the inner loop
- Do not name a variable the same as the function
- Edge cases: empty list, one price, only falling prices, all same prices