# Day 003: Fizz Buzz

Link: https://leetcode.com/problems/fizz-buzz/
Difficulty: Easy

## Question
Given a number n, return a list of strings from 1 to n.
- If the number is divisible by 3 and 5, write "FizzBuzz".
- If it is divisible by 3, write "Fizz".
- If it is divisible by 5, write "Buzz".
- Otherwise, write the number as a string.

## Approach
1. Loop from 1 to n.
2. Check divisible by both 3 and 5 first.
3. Then check 3, then 5.
4. Otherwise, convert the number to a string.

Second version: build the word with "Fizz" and "Buzz" and use the number if the word is empty. This avoids a separate check for 15.

## Complexity
- Time: O(n)
- Space: O(n) for the result list

## What I Learned
- The order of if / elif matters, check the most specific case first
- A string can be built step by step (word += "Fizz")
- Empty string is falsy in Python, so `word or str(i)` works