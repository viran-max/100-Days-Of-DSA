# Day 008: Remove Duplicates from Sorted Array

Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Difficulty: Easy

## Question
You are given a list nums that is sorted in non-decreasing order. Remove the duplicates in place so that each unique number appears only once. Keep the original order.

Return k, the number of unique numbers. The first k positions of nums must hold the unique numbers. What is stored after position k does not matter.

Examples:
- [1, 1, 2] gives k = 2 and nums starts with [1, 2]
- [0, 0, 1, 1, 1, 2, 2, 3, 3, 4] gives k = 5 and nums starts with [0, 1, 2, 3, 4]

## Approach: Two Pointers
1. If the list is empty, return 0.
2. Keep last_unique, the index of the last unique number we wrote. It starts at 0, because the first number is always unique.
3. Loop i from 1 to the end.
4. If nums[i] is different from nums[last_unique], we found a new unique number. Move last_unique forward by one and copy nums[i] there.
5. Return last_unique + 1, because it is an index and the count is one more.

This works because the list is sorted, so equal numbers are always next to each other.

## Complexity
- Time: O(n), one pass
- Space: O(1), no extra list

## What I Learned
- Two pointers: one reads, one writes
- Sorted input means duplicates are neighbors
- last_unique is an index, so the count is last_unique + 1
- Do not use set() when the question asks for in place and O(1) space
- Edge cases: empty list, one element, all same, no duplicates