# Day 013: Rotate Array

Link: https://leetcode.com/problems/rotate-array/
Difficulty: Medium

## Question
You are given a list nums and a number k. Rotate the list to the right by k steps. Do it in place and do not return anything.

Examples:
- nums = [1, 2, 3, 4, 5, 6, 7], k = 3 gives [5, 6, 7, 1, 2, 3, 4]
- nums = [-1, -100, 3, 99], k = 2 gives [3, 99, -1, -100]
- nums = [1, 2], k = 3 gives [2, 1]

## Approach: Slicing
1. If the list is empty, return.
2. Rotating by the length of the list gives the same list, so use k = k % len(nums).
3. The last k elements go to the front, and the rest go after them:
   nums[:] = nums[-k:] + nums[:-k]

Use nums[:] on the left side so the original list is changed. If I wrote nums = ..., it would only change a local variable and the original list would stay the same.

## Complexity
- Time: O(n)
- Space: O(n), because the slices and the joined list are new lists

## Notes
- When k is 0, -0 is the same as 0 in Python. So nums[-0:] is the whole list and nums[:-0] is empty, and the result is still correct.
- This does not meet the O(1) extra space goal of the problem.

## TODO
- Solve with three reverses (reverse all, reverse the first k, reverse the rest) to get O(1) space.
- Solve with an extra list: result[(i + k) % n] = nums[i].

## What I Learned
- Use k % n when k can be bigger than the list
- Slice assignment nums[:] changes the list in place, plain assignment does not
- A short solution can still use extra memory
- Edge cases: k = 0, k = n, k bigger than n, one element, empty list