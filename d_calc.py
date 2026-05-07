from coder import coder
from settings import *

c = coder(N, K, SYSTEMCODE, OUT)
print(c)

vals: list[int] = []
for a in range(2**K):
    for i in range(K):
        c.push(a >> (K - 1 - i) & 1)
    for i in range(N - K):
        c.push(0)
    vals.append(c.out)
    c.total_bits = 0
    c.out = 0
    c.buff = 0
    c.loop = 0

d: list[int] = []
for i in vals:
    for j in vals:
        if i != j:
            d.append(bin(i ^ j).count("1"))

print("d =", set(d))

print("d_min =", min(d))
print("d_max =", max(d))
print("d_sr =", sum(d) / len(d))
