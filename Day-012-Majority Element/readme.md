# Day 012: Majority Element

Link: https://leetcode.com/problems/majority-element/
Difficulty: Easy

## Question
You are given a list nums of size n. Return the majority element, which is the number that appears more than n / 2 times. You can assume the majority element always exists.

Examples:
- [3, 2, 3] gives 3
- [2, 2, 1, 1, 1, 2, 2] gives 2

## Approach 1: Count with list.count()
For each number, call nums.count(num). It looks like one loop, but count() scans the whole list each time.

## Approach 2: Dictionary
Count each number in a dictionary. Return as soon as a count is more than n // 2.

## Approach 3: Sorting
The majority element takes more than half of the positions, so in a sorted list it always covers the middle index n // 2. I used sorted() so the input list is not changed.

## Approach 4: Boyer-Moore Voting
1. Keep a candidate and a count.
2. If count is 0, make the current number the candidate.
3. If the number equals the candidate, add 1 to count. Otherwise subtract 1.
4. At the end, the candidate is the answer.

Why it works: every vote against the candidate cancels one vote for it. The majority element has more than half of all votes, so the other numbers together can not cancel all of its votes. The candidate can change in the middle, but the majority element is the one left at the end.

## Complexity
- Approach 1: Time O(n^2), Space O(1)
- Approach 2: Time O(n), Space O(n)
- Approach 3: Time O(n log n), Space O(n) because of sorted()
- Approach 4: Time O(n), Space O(1)

## Notes
- Boyer-Moore only works when a majority element is guaranteed. For [1, 2, 3] it returns some number that is not a majority. If it is not guaranteed, make a second pass to count the candidate.
- nums.sort() changes the original list, sorted() does not.

## What I Learned
- Built-in functions like count() can hide a loop and make the code O(n^2)
- The middle of a sorted list is always the majority element
- Boyer-Moore voting gives O(1) space with one pass
- Always test every function I write, not only one of them