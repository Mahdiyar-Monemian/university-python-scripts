from math import sqrt

nums = map(int, input().split())
nums = list(nums)
l = len(nums)

avg = sum(nums) / l
var2_top = 0
for n in nums:
    var2_top += (n - avg) * (n - avg)

var2 = var2_top / (l - 1)
var = sqrt(var2)

print(nums)
print(f"avg= {avg}")
print(f"var= sqrt( {var2_top}/({l - 1}) ) = sqrt({var2})")
print(f"var= {var}")