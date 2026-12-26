def remove_num(nums: list[int], val: int) -> int:
    k = 0

    for i in range(len(nums)):
        if nums[i] != val:
            nums[k] = nums[i]
            k += 1

    return k

tests = [
    ([3, 2, 2, 3], 3),
    ([0, 1, 2, 2, 3, 0, 4, 2], 2),
    ([1], 1),
    ([], 5),
    ([1, 2, 3], 4),
    ([4, 4, 4], 4),
]

for nums , val in tests:
    k = remove_num(nums,val)

    print(k,nums[:k])