def move_zeroes_copy(nums: list[int]) -> None:
    k = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            nums[k] = nums[i]
            k += 1

    for i in range(k, len(nums)):
        nums[i] = 0


def move_zeroes(nums: list[int]) -> None:
    j = 0

    for i in range(len(nums)):
        if nums[i] != 0:
            if i != j:
                nums[i], nums[j] = nums[j], nums[i]
            j += 1


tests = [
    [0, 1, 0, 3, 12],
    [0],
    [1, 2, 3],
    [0, 0, 1],
    [],
    [0, 0, 0],
    [4, 0, 5, 0, 6],
]

for nums in tests:
    move_zeroes(nums)
    print(nums)