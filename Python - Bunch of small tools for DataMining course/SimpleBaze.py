import math

print("avg: ", end="")
avg = float(input())
print("var: ", end="")
var = float(input())
print("x: ", end="")
x = float(input())

p_top_power_inside = (x - avg)/var
p_top_power = -0.5*(p_top_power_inside * p_top_power_inside)
p_top = math.pow(math.e, p_top_power)
p_bottom = var * math.sqrt(2 * math.pi)
p = p_top / p_bottom
print(f"p_top = e^(-0.5*{p_top_power_inside}) = e^{p_top_power} = {p_top}")
print(f"p_bot = {var} * {math.sqrt(2 * math.pi)} = {p_bottom}")
print(f"p = {p}")