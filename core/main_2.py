#HTTPExceptions!
#JSON RESPONSES!
#Validation in Query parameter
#Validation in Path parameter

from fastapi import FastAPI,Query , status,HTTPException , Path
from typing import Optional,Annotated
import random
from fastapi.responses import JSONResponse

app = FastAPI()

data_list = [
    {"id" : 1 , "name" : "AJ"},
    {"id" : 2 , "name" : "Ava"},
    {"id" : 3 , "name" : "Alex"},
    {"id" : 4 , "name" : "Bob"},
    {"id" : 5 , "name" : "Chris"}
]

@app.get("/")
def root():
    return JSONResponse(content={"Hello World !"},status_code=status.HTTP_202_ACCEPTED)

#@app.post("/names",status_code=201)
@app.post("/names",status_code=status.HTTP_201_CREATED)
def create_name(name:str):
    obj = {"id" : random.randint(6,1000), "name" : name}
    data_list.append(obj)
    return obj

@app.get("/names")
#def retrieve_names_list(q : str | None = Query(title="search",default=None,max_length=50)):
#def retrieve_names_list(q : str | None = Query(alias="search",default=None,max_length=50)):
def retrieve_names_list(q : str | None = Query(alias="search",description="it will be searched with title you provided",example="ali",default=None,max_length=50)):
    if q: 
        return [item for item in data_list if item["name"] == q]
    return data_list

@app.get("/names/{name_id}")
def retrieve_name_by_id(name_id: int = Path(alains= "obj_id",title="obj id",description="the id of the name in names_list")):
    for name in data_list:
        if name["id"] == name_id:
            return name
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Object Not Found !")

@app.put('/names/{name_id}',status_code=status.HTTP_200_OK)
def update_name(name_id: int, name: str):
    for name_obj in data_list:
        if name_obj["id"] == name_id:
            name_obj["name"] = name
            return name_obj
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Object Not Found !")

@app.delete("/names/{name_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_name(name_id : int):
    for item in data_list :
        if item["id"] == name_id :
            data_list.remove(item)
            return JSONResponse(content={"message":"Object removed successfuly"},status_code=status.HTTP_204_NO_CONTENT)
    
    raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Object Not Found !")