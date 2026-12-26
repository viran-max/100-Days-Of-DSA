# Day 010: Move Zeroes

Link: https://leetcode.com/problems/move-zeroes/
Difficulty: Easy

## Question
You are given a list nums. Move all the 0s to the end of the list. The order of the non-zero numbers must stay the same. Do it in place and do not return anything.

Examples:
- [0, 1, 0, 3, 12] becomes [1, 3, 12, 0, 0]
- [0] stays [0]
- [1, 2, 3] stays [1, 2, 3]

## Approach 1: Copy, then fill with zeros
1. Use a write pointer k. Copy every non-zero number to nums[k] and move k forward.
2. After the loop, set all positions from k to the end to 0.

This is the same pattern as Day 8 and Day 9.

## Approach 2: Swap (one loop)
1. Keep j, the position of the first zero (or the next place for a non-zero number).
2. Loop i over the list. When nums[i] is not 0, swap it with nums[j] and move j forward.
3. Zeroes move to the back by themselves.

If i and j are the same, the swap does nothing, so we can skip it with if i != j.

## Complexity
- Both approaches: Time O(n), Space O(1)
- Approach 1 does two passes. Approach 2 does one pass but may swap more often.

## What I Learned
- The write pointer pattern works for many in place problems
- Swapping keeps the list length the same and pushes zeroes to the back
- Swapping an element with itself is harmless but wasteful
- Edge cases: empty list, all zeroes, no zeroes