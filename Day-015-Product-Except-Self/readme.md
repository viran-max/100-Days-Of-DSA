# Day 015: Product of Array Except Self

Link: https://leetcode.com/problems/product-of-array-except-self/
Difficulty: Medium

## Question
You are given a list nums. Return a list answer where answer[i] is the product of all numbers in nums except nums[i].

Rules:
- Do not use division.
- Run in O(n) time.

Examples:
- [1, 2, 3, 4] gives [24, 12, 8, 6]
- [-1, 1, 0, -3, 3] gives [0, 0, 9, 0, 0]

## Main Idea
answer[i] = (product of all numbers to the left of i) * (product of all numbers to the right of i)

For [1, 2, 3, 4]:
- Left products: [1, 1, 2, 6]
- Right products: [24, 12, 4, 1]
- Multiply each pair: [24, 12, 8, 6]

## Approach: Two passes, no extra lists
1. Make answer = [1] * n.
2. Left to right: store the running left product in answer[i], then multiply the running product (prefix) by nums[i].
3. Right to left: multiply answer[i] by the running right product (suffix), then multiply suffix by nums[i].
4. Return answer.

The order matters. Write the value first, then update the running product. Otherwise nums[i] would be included in its own answer.

## Why not division?
The idea is to find the total product and divide by nums[i]. This breaks when the list has zeroes:
- The total product becomes 0.
- At the position of a zero, we would divide 0 by 0, which crashes.
- Even if we skip the crash, the answer at that position should be the product of the other numbers, not 0.

The prefix and suffix idea works with zeroes without any special case.

## Complexity
- Time: O(n), two passes
- Space: O(1) extra, not counting the output list

## TODO
- Code the brute force version (O(n^2)) and compare the speed.
- Code the version with separate prefix and suffix lists (O(n) extra space).

## What I Learned
- Prefix idea again, this time with products instead of sums (Day 7)
- Running variables (prefix and suffix) can replace extra lists
- Update the running value after using it
- Edge cases: two elements, one zero, two zeroes, negative numbers