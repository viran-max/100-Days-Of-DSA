def rotate(nums: list[int],k:int) -> None:
    if not nums:
        return
    k = k % len(nums)
    nums[:] = nums[-k:] + nums[:-k]

tests = [
    ([1,2,3,4,5,6,7], 3),
    ([-1,-100,3,99],2),
    ([1], 5),
    ([1, 2], 3),
    ([1, 2, 3], 0),
    ([1, 2, 3, 4, 5, 6], 6),
    ([1, 2, 3, 4, 5], 1),
    ([], 3)
]

for nums,k in tests:
    rotate(nums,k)
    print(nums)