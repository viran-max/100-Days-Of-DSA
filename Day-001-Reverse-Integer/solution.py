def reverse_num(x:int):
    rev = 0
    sign = -1 if x < 0 else 1
    x = abs(x)

    while x > 0:
        digit = x % 10
        rev = rev * 10 + digit
        x = x // 10

    rev = rev * sign
    if rev < -(2**31) or rev > (2**31 -1):
        return 0

    return rev

print(reverse_num(100))
print(reverse_num(321))
print(reverse_num(-326357468444))