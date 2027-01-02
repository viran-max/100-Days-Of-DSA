def reverse_string(s: list[str]) -> None:
    left = 0
    right = len(s) - 1

    while left < right:
        s[left], s[right] = s[right], s[left]
        left += 1
        right -= 1

tests = [
    ["h","e","l","l","o"],
    ["H", "a", "n", "n", "a", "h"],
    ["a"],
    ["a", "b"],
    [],
    ["a", "b", "c"],
    ["a", "b", "c", "d"],
]

for s in tests:
    reverse_string(s)
    print(s)