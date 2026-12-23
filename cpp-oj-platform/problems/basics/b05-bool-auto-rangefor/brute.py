import math


def is_prime(x):
    if x < 2:
        return False
    if x == 2:
        return True
    if x % 2 == 0:
        return False
    r = math.isqrt(x)
    for d in range(3, r + 1, 2):
        if x % d == 0:
            return False
    return True


def solve(text):
    nums = list(map(int, text.split()))
    n = nums[0]
    primes = [x for x in nums[1:1 + n] if is_prime(x)]
    if not primes:
        return "0 none\n"
    return f"{len(primes)} {max(primes)}\n"
