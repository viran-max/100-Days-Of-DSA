# Day 002: Palindrome Number

Link: https://leetcode.com/problems/palindrome-number/
Difficulty: Easy

## Question
You are given an integer x. Return True if it reads the same forward and backward. Otherwise return False.

Examples:
- 121 gives True
- -121 gives False
- 10 gives False

## Approach
1. If x is negative, return False.
2. Save the original number.
3. Reverse the number using x % 10 and x // 10.
4. Compare the reversed number with the original.

## Complexity
- Time: O(log x), one step for each digit
- Space: O(1)

## What I Learned
- Reversing digits (Day 1) can be reused to solve new problems
- Negative numbers can never be palindromes because of the minus sign
- Return the comparison directly instead of using if/else