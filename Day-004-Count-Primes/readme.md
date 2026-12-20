# Day 004: Count Primes

Link: https://leetcode.com/problems/count-primes/
Difficulty: Medium

## Question
Given an integer n, return how many prime numbers are strictly less than n.

Examples:
- 10 gives 4 (2, 3, 5, 7)
- 0 gives 0
- 1 gives 0

## Approach 1: Check every number
1. Loop from 2 to n - 1.
2. For each number, try dividing by 2 up to its square root.
3. If nothing divides it, it is prime.

## Approach 2: Sieve of Eratosthenes
1. Make a list of True values for 0 to n - 1.
2. Mark 0 and 1 as False.
3. For each prime p up to the square root of n, mark its multiples as False.
4. Start marking from p * p, because smaller multiples were already marked by smaller primes.
5. The number of True values left is the answer.

## Speed Test (n = 5,000,000)
- Approach 1: about 19 seconds
- Approach 2: about 0.2 seconds

## Complexity
- Approach 1: Time O(n * sqrt(n)), Space O(1)
- Approach 2: Time O(n log log n), Space O(n)

## What I Learned
- A better algorithm can be about 100 times faster in the same language
- Checking up to the square root is enough to find a divisor
- Sieve trades extra memory for much less time
- Start crossing out multiples from p * p