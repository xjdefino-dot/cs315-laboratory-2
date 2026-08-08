from fastapi import FastAPI, Path, Query
from typing import Dict, Any

app = FastAPI()

prices = [15.50, 99.99, 45.00, 250.00, 12.00, 500.25, 75.10]


@app.get("/price")
async def get_prices(prices: float = Query(1, ge=0.0, le=1000.0)):
    if prices < 0:
        return {"message": "Price must be greater than 0"}
    elif prices > 1000:
        return {"message": "Price must be less than 1000"}
    else:
        return {"message": "Price is valid"}
    return {"message": prices}


# Problem 2
employee_db : dict[int , str] = {
1001: "Alice Johnson",
1002: "Bob Smith",
1003: "Charlie Davis"
}

@app.get("/employee/{emp_id}")
async def employees(emp_id: int = Path(..., ge=1000, lt=10000, title="Employee ID", description="4 digit employee ID")):
    return {"message": "Problem 2", "Employee ID": emp_id}


