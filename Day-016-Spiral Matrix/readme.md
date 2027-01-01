# Day 016: Spiral Matrix

Link: https://leetcode.com/problems/spiral-matrix/
Difficulty: Medium

## Question
You are given a matrix with m rows and n columns. Return all the elements in spiral order: start at the top-left, go right, then down, then left, then up, and keep going inward.

Examples:
- [[1, 2, 3], [4, 5, 6], [7, 8, 9]] gives [1, 2, 3, 6, 9, 8, 7, 4, 5]
- [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]] gives [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

## Approach: Four boundaries
Keep four variables for the part of the matrix that is not read yet: top, bottom, left and right.

Each round has four steps. After each step, one boundary moves inward.
1. Right: read the top row from left to right, then top += 1.
2. Down: read the right column from top to bottom, then right -= 1.
3. Left: read the bottom row from right to left, then bottom -= 1.
4. Up: read the left column from bottom to top, then left += 1.

Repeat while top <= bottom and left <= right.

## The trap: one row or one column
After step 1 (or step 2), the matrix may have no rows (or no columns) left. If I still run step 3 or step 4, the same elements are added again.

So steps 3 and 4 have a check:
- Before step 3: top <= bottom
- Before step 4: left <= right

Without these checks, [[1, 2, 3]] gives duplicate numbers.

## Complexity
- Time: O(m * n), every element is visited once
- Space: O(1) extra, not counting the output list

## Notes
- The problem says the matrix has at least one element. I added a check for an empty matrix anyway.

## TODO
- Solve with a direction list [(0, 1), (1, 0), (0, -1), (-1, 0)] and turn when the next cell is out of the matrix or already visited. Compare the two methods.

## What I Learned
- Moving boundaries make matrix traversal easy to control
- Update the boundary right after finishing a side
- Single row and single column are the main edge cases
- Test non-square matrices too (3x2 and 2x3)