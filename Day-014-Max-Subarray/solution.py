def max_subarray(nums: list[int]) -> int:
    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum


tests = [
    [-2, 1, -3, 4, -1, 2, 1, -5, 4],
    [1],
    [5, 4, -1, 7, 8],
    [-1],
    [-3, -2, -1],
    [2, -1, 2],
    [-2, -1],
    [0, 0, 0],
    [1, 2, 3, 4],
]

for nums in tests:
    print(max_subarray(nums))