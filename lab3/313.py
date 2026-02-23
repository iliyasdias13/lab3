import math
def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

nums = list(map(int, input().split()))
primes = list(filter(lambda x: is_prime(x), nums)) #фильтрует и тек тру калдырад

if primes:
    print(*primes)
else:
    print("No primes")
