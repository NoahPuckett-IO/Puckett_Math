"""Check the prime odd part matching at every prefix through LIMIT."""
from math import isqrt

LIMIT = 200_000
prime = bytearray([1]) * (LIMIT + 1)
for i in range(2, isqrt(LIMIT) + 1):
    if prime[i]:
        prime[i*i::i] = bytes((LIMIT - i*i)//i + 1)

# At a fixed lower neighbor, smaller exponents give larger evens.
# A move first becomes necessary when the next larger even appears.
previous = {}
upper = {}
count = 0
for a in range(1, LIMIT.bit_length()):
    for p in range(3, (LIMIT >> a) + 1, 2):
        if not prime[p]:
            continue
        x = p << a
        low = x - p
        count += 1
        if low in previous:
            assert x < previous[low]
            assert x + p <= previous[low]
            assert x + p not in previous and x + p not in upper
            upper[x + p] = x
        assert low not in upper
        previous[low] = x
print(f"{count} evens, {len(upper)} moves through {LIMIT}")