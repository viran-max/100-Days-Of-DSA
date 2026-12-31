def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [1] * n

    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


tests = [
    [1, 2, 3, 4],
    [-1, 1, 0, -3, 3],
    [2, 3],
    [0, 0],
    [5, 0, 2],
    [1, 1, 1, 1],
    [-1, 2],
]

for nums in tests:
    print(product_except_self(nums))