def running_sum(nums : list[int]) -> list[int]:
    sum_lst = []
    total = 0
    for num in nums:
        total += num
        sum_lst.append(total)

    return sum_lst


print(running_sum([1, 2, 3, 4]))      # [1, 3, 6, 10]
print(running_sum([1, 1, 1, 1, 1]))   # [1, 2, 3, 4, 5]
print(running_sum([3, 1, 2, 10, 1]))  # [3, 4, 6, 16, 17]
print(running_sum([5]))               # [5]
print(running_sum([-1, 2, -3]))       # [-1, 1, -2]
