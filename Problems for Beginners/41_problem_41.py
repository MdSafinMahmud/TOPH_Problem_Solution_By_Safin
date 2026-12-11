import math

n = int(input())

if n == 1:
    print(2)
else:
    limit = int(n * (math.log(n) + math.log(math.log(n)))) + 10


    is_prime = bytearray(b"\x01") * (limit // 2 + 1)
    is_prime[0] = 0

    
    for p in range(3, math.isqrt(limit) + 1, 2):
        if is_prime[p // 2]:
            start = (p * p) // 2
            count = (len(is_prime) - 1 - start) // p + 1
            is_prime[start::p] = b"\x00" * count

    
    pos = 0

    for _ in range(n - 1):
        pos = is_prime.find(b"\x01", pos + 1)

    print(2 * pos + 1)
