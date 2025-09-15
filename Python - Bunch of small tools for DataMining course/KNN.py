from math import sqrt

def d1(a, b):
    return abs(a[0]-b[0]) + abs(a[1] - b[1])

def d2(a, b):
    x = abs(a[0]-b[0])
    y = abs(a[1] - b[1])
    return sqrt(x*x + y*y)

a = (20, 35)
B = [
    (40,20),
    (50,50),
    (60,90),
    (10,25),
    (70,70),
    (60,10),
    (25,80)
]

L = []

for b in B:
    print(f"d2({a}, {b}) = {d2(a, b)}")
    l.append(((a,b), d2(a,b)))

L.sort(key= lambda x: x[1])

print("sorted:")
for l in L:
    print(L)