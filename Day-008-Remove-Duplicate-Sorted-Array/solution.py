def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0

    k = 0

    for i in range(1,len(nums)):
        if nums[i] != nums[k]:
            k += 1
            nums[k] = nums[i]

    return k+1
            

    

tests = [
    [1, 1, 2],
    [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
    [1],
    [],
    [1, 2, 3],
    [2, 2, 2, 2],
]

for nums in tests:
    k = remove_duplicates(nums)
    print(k, nums[:k])