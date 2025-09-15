import pyomo.environ as pyo

model = pyo.ConcreteModel()

model.t = pyo.Set(initialize = [1,2,3,4])

model.x = pyo.Var(model.t, domain=pyo.NonNegativeIntegers)
model.y = pyo.Var(model.t, domain=pyo.NonNegativeIntegers)
model.wp = pyo.Var(model.t, domain=pyo.NonNegativeIntegers)
model.wpp = pyo.Var(model.t, domain=pyo.NonNegativeIntegers)
model.v = pyo.Var(model.t, model.t, domain=pyo.NonNegativeIntegers)

model.obj = pyo.Objective(expr = (
    400*sum(model.x[t] for t in model.t) +
    100*sum(model.y[t] for t in model.t) +
    700*sum(model.wp[t] for t in model.t) +
    600*sum(model.wpp[t] for t in model.t) +
    sum((tp - t)*110*model.v[t, tp] for t in model.t for tp in range(t+1, 5))
    ), 
                          sense=pyo.minimize)

# ------------------------------Constraints------------------------------
model.constraints = pyo.ConstraintList()

model.constraints.add(0 + model.x[1] == (40 - sum(model.v[1, tp] for tp in range(2, 5))) + model.y[1])
model.constraints.add(model.y[1] + model.x[2] == (70 + sum(model.v[t,2] for t in range(1,2)) - sum(model.v[2, tp] for tp in range(3, 5))) + model.y[2])
model.constraints.add(model.y[2] + model.x[3] == (50 + sum(model.v[t,3] for t in range(1,3)) - sum(model.v[3, tp] for tp in range(4, 5))) + model.y[3])
model.constraints.add(model.y[3] + model.x[4] == (20 + sum(model.v[t,4] for t in range(1,4))) + model.y[4])

model.constraints.add(model.x[1] - 50 == model.wp[1] - model.wpp[1])
model.constraints.add(model.x[2] - model.x[1] == model.wp[2] - model.wpp[2])
model.constraints.add(model.x[3] - model.x[2] == model.wp[3] - model.wpp[3])
model.constraints.add(model.x[4] - model.x[3] == model.wp[4] - model.wpp[4])

# ------------------------------Solution------------------------------
solver = pyo.SolverFactory('glpk', executable=r"C:\Program Files\winglpk-4.65\glpk-4.65\w64\glpsol.exe")
result = solver.solve(model)
print("Solver's status :", result.solver.status)
print("Solver's termination condition :", result.solver.termination_condition)
print("\nOptimal Solution :")

for t in model.t:
    print(f"X{t}: {model.x[t]()}")

for t in model.t:
    print(f"Y{t}: {model.y[t]()}")

for t in model.t:
    print(f"W'{t}: {model.wp[t]()}")

for t in model.t:
    print(f"W''{t}: {model.wpp[t]()}")

for t in model.t:
    for tp in range(t+1, 5):
        print(f"V{t}{tp}: {model.v[t,tp]()}")

print("Objective function's value (z) =", model.obj())


# ------------------------------Output------------------------------
"""
Solver's status : ok
Solver's termination condition : optimal

Optimal Solution :
X1: 45.0
X2: 45.0
X3: 45.0
X4: 45.0
Y1: 5.0
Y2: 0.0
Y3: 0.0
Y4: 0.0
W'1: 0.0
W'2: 0.0
W'3: 0.0
W'4: 0.0
W''1: 5.0
W''2: 0.0
W''3: 0.0
W''4: 0.0
V12: 0.0
V13: 0.0
V14: 0.0
V23: 0.0
V24: 20.0
V34: 5.0
Objective function's value (z) = 80450.0
"""