def majority_element_count(nums: list[int]) -> int:
    n = len(nums)

    for num in nums:
        if nums.count(num) > n // 2:
            return num


def majority_element_dict(nums: list[int]) -> int:
    freq = {}

    for num in nums:
        freq[num] = freq.get(num, 0) + 1

        if freq[num] > len(nums) // 2:
            return num


def majority_element_sort(nums: list[int]) -> int:
    return sorted(nums)[len(nums) // 2]


def majority_element(nums: list[int]) -> int:
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate


tests = [
    [3, 2, 3],
    [2, 2, 1, 1, 1, 2, 2],
    [1],
    [5, 5, 5, 5],
    [1, 2, 1],
    [6, 5, 5],
    [-1, -1, 2, 2, -1],
    [1, 2, 2],
]

for nums in tests:
    results = [
        majority_element_count(nums),
        majority_element_dict(nums),
        majority_element_sort(nums),
        majority_element(nums),
    ]
    print(results)