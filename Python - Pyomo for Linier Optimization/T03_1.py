import pyomo.environ as pyo

model = pyo.ConcreteModel()

model.i = pyo.Set(initialize = [0,1,2])
model.j = pyo.Set(initialize = [0,1,2,3,4,5]) # 5 for river

model.x = pyo.Var(model.i, domain=pyo.NonNegativeReals)
model.y = pyo.Var(model.i, model.j, domain=pyo.NonNegativeReals)
model.d = pyo.Var(model.j, domain=pyo.NonNegativeReals)
model.w = pyo.Var(model.j, domain=pyo.NonNegativeReals)

model.obj = pyo.Objective(expr = (18*model.d[1] + 24*model.d[2] + 11*model.d[3] + 7*model.d[4] 
                          - 6*model.x[0] - model.y[1, 0] - 1.33333 * model.y[2, 0] 
                          - model.d[1] - 8*model.d[2] - 4*model.d[3] - 5*model.d[4]), 
                          sense=pyo.maximize)

# ------------------------------Constraints------------------------------
model.constraints = pyo.ConstraintList()

# Limit of selling drugs
model.constraints.add(model.d[1] <= 5000)
model.constraints.add(model.d[2] <= 5000)

# Limit of time
model.constraints.add(model.y[1, 0] + 2/3*model.y[2, 0] + 2*model.d[1] + 3*model.d[2] + model.d[3] + model.d[4] <= 6000)

# The equations
model.constraints.add(model.x[0] >= model.x[1] + model.x[2])
model.constraints.add(model.y[1,0] >= model.y[1,1] + model.y[1,2] + model.y[1,3])
model.constraints.add(model.y[2,0] >= model.y[2,1] + model.y[2,2] + model.y[2,4])
model.constraints.add(model.w[0] == model.w[1] + model.w[2])
model.constraints.add(model.w[0] == model.w[3] + model.w[4] + model.w[5])
model.constraints.add(model.w[1] == model.d[1])
model.constraints.add(model.w[2] == 0.8*model.d[2])

# The "ماده تولیدی" equations
model.constraints.add(model.y[1,0] == 2*model.x[1])
model.constraints.add(model.y[2,0] == 3*model.x[2])

# The drugs equations
model.constraints.add(model.d[1] == 1/2*model.y[1,1])
model.constraints.add(model.d[1] == model.y[2,1])
model.constraints.add(model.d[2] == 1/2*model.y[2,2])
model.constraints.add(model.d[2] == model.y[1,2])
model.constraints.add(model.d[3] == 5/4*model.w[3])
model.constraints.add(model.d[3] == 1/2*model.y[1,3])
model.constraints.add(model.d[4] == model.w[4])
model.constraints.add(model.d[4] == 1/2*model.y[2,4])

# The limit of river condition
model.constraints.add(model.w[5] <= 1000)

# ------------------------------Solution------------------------------
solver = pyo.SolverFactory('glpk', executable=r"C:\Program Files\winglpk-4.65\glpk-4.65\w64\glpsol.exe")
result = solver.solve(model)
print("Solver's status :", result.solver.status)
print("Solver's termination condition :", result.solver.termination_condition)
print("\nOptimal Solution :")

for i in model.i:
    if model.x[i]() != None:
        print(f"X{i}: {model.x[i]()}")

for i in model.i:
    for j in model.j:
        if model.y[i,j]() != None:
            print(f"Y{i}{j}: {model.y[i,j]()}")

for j in model.j:
    if model.d[j]() != None:
        print(f"d{j}: {model.d[j]()}")

for j in model.j:
    if model.w[j]() != None:
        print(f"w{j}: {model.w[j]()}")

print("Objective function's value (z) =", model.obj())


# ------------------------------Output------------------------------
"""
Solver's status : ok
Solver's termination condition : optimal

Optimal Solution :
X0: 1742.57425742574
X1: 1356.43564356436
X2: 386.138613861386
Y10: 2712.87128712871
Y11: 2316.83168316832
Y12: 0.0
Y13: 396.039603960396
Y20: 1158.41584158416
Y21: 1158.41584158416
Y22: 0.0
Y24: 0.0
d1: 1158.41584158416
d2: 0.0
d3: 198.019801980198
d4: 0.0
w0: 1158.41584158416
w1: 1158.41584158416
w2: 0.0
w3: 158.415841584158
w4: 0.0
w5: 1000.0
Objective function's value (z) = 6366.340495049548
"""