# Day 006: Plus One

Link: https://leetcode.com/problems/plus-one/
Difficulty: Easy

## Question
You are given a list of digits that represents a non-negative number. The first digit is the most significant. Add one to the number and return the new list of digits.

Examples:
- [1, 2, 3] gives [1, 2, 4]
- [4, 3, 2, 9] gives [4, 3, 3, 0]
- [9, 9, 9] gives [1, 0, 0, 0]

## Approach
Work like adding by hand.
1. Start from the last digit and move left.
2. If the digit is less than 9, add 1 and return right away.
3. If the digit is 9, change it to 0 and carry 1 to the next digit.
4. If the loop ends, all digits were 9, so put 1 at the front.

I did not convert the list to an integer. Working on digits directly is the expected way and does not depend on the size of the number.

## Complexity
- Time: O(n), where n is the number of digits
- Space: O(1) extra space (O(n) only when all digits are 9, to build the new list)

## Notes
- This solution changes the input list. If we must keep the original, make a copy first.

## What I Learned
- Loop from right to left to handle a carry
- Return early when no carry is left
- All 9s is the special case where the list grows by one digit
- Edge cases to test: [0], [9], [9, 9], [1, 9, 9]