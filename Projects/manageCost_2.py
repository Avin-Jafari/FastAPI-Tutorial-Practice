# this is with pydantic and checked with AI :
from fastapi import FastAPI, HTTPException, status, Response
from pydantic import BaseModel

app = FastAPI()

# Data Storage
costs = {}
next_id = 1


# Data Model
class Cost(BaseModel):
    description: str
    amount: float


@app.get("/")
def root():
    return {"message": "Hello! This is the Expense Manager!"}


# CREATE
@app.post("/cost", status_code=status.HTTP_201_CREATED)
def create_cost(cost: Cost):
    global next_id

    obj = {
        "id": next_id,
        "description": cost.description,
        "amount": cost.amount
    }

    costs[next_id] = obj
    next_id += 1

    return obj


# READ ALL
@app.get("/cost")
def get_all_costs():
    return list(costs.values())


# READ ONE
@app.get("/cost/{cost_id}")
def get_cost_by_id(cost_id: int):

    if cost_id not in costs:
        raise HTTPException(
            status_code=404,
            detail="Cost Not Found!"
        )

    return costs[cost_id]


# UPDATE
@app.put("/cost/{cost_id}")
def update_cost(cost_id: int, cost: Cost):

    if cost_id not in costs:
        raise HTTPException(
            status_code=404,
            detail="Cost Not Found!"
        )

    costs[cost_id]["description"] = cost.description
    costs[cost_id]["amount"] = cost.amount

    return costs[cost_id]


# DELETE
@app.delete(
    "/cost/{cost_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_cost(cost_id: int):

    if cost_id not in costs:
        raise HTTPException(
            status_code=404,
            detail="Cost Not Found!"
        )

    del costs[cost_id]

    return Response(status_code=status.HTTP_204_NO_CONTENT)