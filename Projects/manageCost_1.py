from fastapi import FastAPI,Query,status,HTTPException
import random
from contextlib import asynccontextmanager

app = FastAPI()
@asynccontextmanager
async def startup_event():
    print("Starting The Application")
    yield
    print("Shuting Down The Application")

#ex : {'id': 1 , 'description':'food', 'amount' : 200}
data_list = []

@app.get("/")
def Root(status_code=status.HTTP_200_OK):
    return {"message" : "Hello This is the Cost/Expeness Manager!"}

@app.post("/cost",status_code=status.HTTP_201_CREATED)
def create_cost(description : str , amount : float):
    obj = {"id" : random.randint(1, 1000) , "description" : description , "amount" : amount}
    data_list.append(obj)
    return obj

@app.get("/cost")
def get_all_costs(status_code=status.HTTP_200_OK):
    return data_list

@app.get("/cost/{cost_id}")
def get_cost_by_id(cost_id : int):
    for cost in data_list:
        if cost["id"] == cost_id:
            return cost
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Cost Not Found !")

@app.put("/cost/{cost_id}",status_code=status.HTTP_200_OK)
def update_cost(cost_id : int , description : str , amount : float):
    for cost in data_list:
        if cost["id"] == cost_id:
            cost["description"] = description
            cost["amount"] = amount
            return cost
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Cost Not Found !")

@app.delete("/cost/{cost_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_cost(cost_id : int):
    for cost in data_list:
        if cost["id"] == cost_id:
            data_list.remove(cost)
            return {"message" : "Cost Deleted Successfully!"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Cost Not Found !")
