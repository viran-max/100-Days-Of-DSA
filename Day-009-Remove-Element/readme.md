# Day 009: Remove Element

Link: https://leetcode.com/problems/remove-element/
Difficulty: Easy

## Question
You are given a list nums and a number val. Remove all occurrences of val from nums in place. Return k, the number of elements that are not equal to val. The first k positions of nums must hold those elements. What is stored after position k does not matter.

Examples:
- nums = [3, 2, 2, 3], val = 3 gives k = 2 and nums starts with [2, 2]
- nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2 gives k = 5 and nums starts with [0, 1, 3, 0, 4]

## Approach: Two Pointers
1. Keep k, the position where the next kept element goes. It starts at 0.
2. Loop i over the whole list.
3. If nums[i] is not equal to val, copy it to nums[k] and move k forward.
4. Return k. It is the count of elements we kept.

## My first try (wrong)
I used pop(i) for each match and returned the number of removed elements.
- k counted the removed elements, but the question needs the kept elements.
- pop(i) shifts the rest of the list every time, so it is O(n^2) in the worst case.
- An early return for short lists gave wrong answers for [] and [1] with val = 1.

## Complexity
- Time: O(n), one pass
- Space: O(1), no extra list

## Notes
- If val is rare, we can swap val with the last element and shrink the list. That does fewer writes, but the order of elements changes.

## What I Learned
- Read what the return value means before writing code
- Do not add shortcuts for edge cases, a correct loop handles them
- The same write-pointer pattern solves Day 8 and Day 9, only the condition changes
- Edge cases: empty list, all equal to val, none equal to val