# Day 017: Reverse String

Link: https://leetcode.com/problems/reverse-string/
Difficulty: Easy

## Question
You are given a list of characters s. Reverse the list in place. Do not return anything.

Examples:
- ["h", "e", "l", "l", "o"] becomes ["o", "l", "l", "e", "h"]
- ["H", "a", "n", "n", "a", "h"] becomes ["h", "a", "n", "n", "a", "H"]

## Approach: Two Pointers
1. Put left at the start and right at the end.
2. Swap s[left] and s[right].
3. Move left forward and right backward.
4. Stop when left is not smaller than right.

## Why left < right?
- For an odd length, the pointers meet at the middle element. It has no partner, so nothing to swap.
- For an even length, the pointers cross each other after the last swap.
- Using left <= right would swap the middle element with itself, which does nothing but is not needed.

## Complexity
- Time: O(n), about n / 2 swaps
- Space: O(1)

## Notes
- The input is a list of characters, not a string, because Python strings can not be changed. Writing text[0] = "x" on a string gives a TypeError.
- This reverse helper is also used in Rotate Array (three reverses) and other problems.

## TODO
- Solve with one index i and loop only for i in range(len(s) // 2), swapping s[i] with s[len(s) - 1 - i].

## What I Learned
- Two pointers from both ends, moving inward
- Python swaps two values in one line: a, b = b, a
- Only half of the list needs to be visited
- Edge cases: empty list, one element, odd and even length