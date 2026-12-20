def count_primes(n: int) -> int:
    if n < 1:
        return 0
    count = 0

    for num in range(2,n):
        is_prime = True
        for i in range(2,int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            count = count + 1

    return count


# print(count_primes(10))  
# print(count_primes(0))   
# print(count_primes(1))   
# print(count_primes(2))   
# print(count_primes(100)) 

# print(count_primes(-4))

import time

start = time.time()
print(count_primes(5_000_000))
print(time.time() - start)