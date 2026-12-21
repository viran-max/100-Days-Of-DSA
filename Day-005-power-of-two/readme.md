# Day 005: Power of Two

Link: https://leetcode.com/problems/power-of-two/
Difficulty: Easy

## Question
Given an integer n, return True if it is a power of two. Otherwise return False.

Examples:
- 1 gives True (2^0)
- 16 gives True (2^4)
- 3 gives False
- 0 gives False
- -8 gives False

## Approach 1: Divide by 2
1. If n is 0 or negative, return False.
2. While n is divisible by 2, divide it by 2.
3. If we end with 1, it is a power of two.

## Approach 2: Bit trick
A power of two has only one bit set to 1 in binary.
- 8 is 1000 and 7 is 0111, so 8 & 7 = 0
- 12 is 1100 and 11 is 1011, so 12 & 11 = 1000 (not 0)

So n is a power of two when n > 0 and (n & (n - 1)) == 0.
The expression n & (n - 1) removes the lowest set bit.

## Complexity
- Approach 1: Time O(log n), Space O(1)
- Approach 2: Time O(1), Space O(1)

## What I Learned
- Always handle 0 and negative numbers first to avoid an infinite loop
- n & (n - 1) removes the lowest set bit of n
- A power of two has exactly one bit set
- In Python, & has higher priority than ==, but brackets make it easier to read