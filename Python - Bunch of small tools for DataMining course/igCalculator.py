from math import log2

A = [0.3, 0.7]

H_A = 0

print("-(", end="")
for a in A:
    print(f"({a})log2({a}) +", end="")
print(")")

print("-(", end="")
for a in A:
    print(f"{a * log2(a)} +", end="")
    H_A += a * log2(a)
print(")")

H_A = -H_A

print(H_A)