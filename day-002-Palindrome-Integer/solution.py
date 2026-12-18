def is_palindrome(x:int):
    if x < 0:
        return False
    rev = 0
    original = x

    while x > 0:
        digit = x % 10
        rev = rev * 10 + digit
        x = x // 10

    # if original == rev:
    #     return True

    # else:
    #     return False
    return original == rev

print(is_palindrome(121))
print(is_palindrome(-121))
print(is_palindrome(151))
print(is_palindrome(123321))