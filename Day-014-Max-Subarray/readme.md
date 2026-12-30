# Day 014: Maximum Subarray

Link: https://leetcode.com/problems/maximum-subarray/
Difficulty: Medium

## Question
You are given a list of integers nums. Find the contiguous subarray (at least one number) with the largest sum and return that sum.

Examples:
- [-2, 1, -3, 4, -1, 2, 1, -5, 4] gives 6 (subarray [4, -1, 2, 1])
- [1] gives 1
- [5, 4, -1, 7, 8] gives 23
- [-3, -2, -1] gives -1

## Approach 1: Brute force (not coded yet)
For every start index, add numbers one by one up to every end index and keep the largest sum. This is O(n^2).

## Approach 2: Kadane's Algorithm
At each number, choose between two options:
- extend the previous subarray, or
- start a new subarray from this number.

1. Set current_sum and max_sum to nums[0].
2. For each next number, current_sum = max(num, current_sum + num).
3. max_sum = max(max_sum, current_sum).
4. Return max_sum.

If the previous sum is negative, it only makes the new sum smaller, so we drop it and start again from the current number.

## Example Walkthrough
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

| Number | current_sum | max_sum |
|---|---|---|
| -2 | -2 | -2 |
| 1 | 1 | 1 |
| -3 | -2 | 1 |
| 4 | 4 | 4 |
| -1 | 3 | 4 |
| 2 | 5 | 5 |
| 1 | 6 | 6 |
| -5 | 1 | 6 |
| 4 | 5 | 6 |

The answer is 6.

## Complexity
- Approach 1: Time O(n^2), Space O(1)
- Approach 2: Time O(n), Space O(1)

## Notes
- Do not start max_sum at 0. For a list of only negative numbers, the answer is negative, so starting at 0 gives a wrong answer.
- The problem guarantees at least one number, so an empty list is not handled.

## TODO
- Code the brute force version and compare the speed.
- Return the start and end index of the best subarray.

## What I Learned
- Kadane's algorithm: one pass, keep the best sum ending at the current number
- Same idea as Day 11: remember the best result so far in one variable
- Start from nums[0], not from 0, to handle all negative numbers
- Edge cases: one number, all negative, all zero, a big negative number in the middle