def fizz_buzz(n:int) -> list[str]:
    fizz_lst = []

    for i in range (1,n+1):
        if i % 3 == 0 and i % 5 == 0:
            fizz_lst.append("FizzBuzz")
        elif i % 3 == 0:
            fizz_lst.append("Fizz")

        elif i % 5 == 0:
            fizz_lst.append("Buzz")

        else:
            fizz_lst.append(str(i));

    return fizz_lst


print(fizz_buzz(3))
print(fizz_buzz(5))
print(fizz_buzz(15))