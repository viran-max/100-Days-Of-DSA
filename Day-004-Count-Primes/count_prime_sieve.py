def count_primes_sieve(n: int) -> int:
    if n < 3:
        return 0

    is_prime = [True] * n
    is_prime[0] = False
    is_prime[1] = False

    for p in range(2, int(n ** 0.5) + 1):
        if is_prime[p]:
            for multiple in range(p*p, n, p):
                is_prime[multiple] = False

    return sum(is_prime)

import time

start = time.time()
print(count_primes_sieve(5_000_000))
print(time.time() - start)