# Day 007: Running Sum of 1d Array

Link: https://leetcode.com/problems/running-sum-of-1d-array/
Difficulty: Easy

## Question
Given a list nums, return a new list where each position holds the sum of all numbers from the start up to that position.

Examples:
- [1, 2, 3, 4] gives [1, 3, 6, 10]
- [1, 1, 1, 1, 1] gives [1, 2, 3, 4, 5]
- [3, 1, 2, 10, 1] gives [3, 4, 6, 16, 17]

## Approach 1: Add from the start each time
For each position, loop from index 0 up to that position and add the numbers.
This repeats the same additions again and again.

## Approach 2: Keep a running total
1. Start with total = 0.
2. For each number, add it to total.
3. Append total to the result.

The new answer is the previous answer plus the current number, so we never add old numbers again.

## Complexity
- Approach 1: Time O(n^2), Space O(n)
- Approach 2: Time O(n), Space O(n) for the result

## Notes
- We can also update nums in place to use O(1) extra space, but that changes the input.
- This idea is called prefix sum. It is used in many later problems.

## What I Learned
- Reuse the previous answer instead of repeating work
- Prefix sum turns O(n^2) into O(n)
- Empty list should return an empty list