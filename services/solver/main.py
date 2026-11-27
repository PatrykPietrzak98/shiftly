from fastapi import FastAPI
from ortools.sat.python import cp_model

app = FastAPI(title="Shiftly solver")


@app.get("/health")
def health():
    # Mini-test, że OR-Tools działa: znajdź x + y == 10, x > y
    model = cp_model.CpModel()
    x = model.new_int_var(0, 10, "x")
    y = model.new_int_var(0, 10, "y")
    model.add(x + y == 10)
    model.add(x > y)
    solver = cp_model.CpSolver()
    status = solver.solve(model)
    return {
        "status": "ok",
        "ortools": solver.status_name(status),
        "x": solver.value(x),
        "y": solver.value(y),
    }
