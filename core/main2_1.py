'''from dataclasses import dataclass
@dataclass
class Student :
    name : str
    age : int
    
names_list = []
@app.post("/names")
def create_names(student : Student):
    name_obj = {"id" : random.randinr(1,100) , "name" : student.name}
    names_list.append(name_obj)
    return name_obj'''

'''
#this will bring all info without any mask :
@app.get("/names/allinfo")
def get_all():
    return data_list''' 

from fastapi import FastAPI, Query, HTTPException, status, Path
from schemas import (
    PersonCreateSchema,
    PersonResponseSchema,
    PersonUpdateSchema
)

app = FastAPI()

data_list = [
    {"id": 1, "name": "AJ"},
    {"id": 2, "name": "Ava"},
    {"id": 3, "name": "Alex"},
    {"id": 4, "name": "Bob"},
    {"id": 5, "name": "Chris"}
]

name_id = 6


@app.get("/")
def root():
    return {"message": "Hello!"}


# CREATE
@app.post(
    "/names",
    status_code=status.HTTP_201_CREATED,
    response_model=PersonResponseSchema
)
def create_names(person: PersonCreateSchema):
    global name_id

    obj = {"id": name_id, "name": person.name}
    data_list.append(obj)
    name_id += 1

    return obj


# READ ALL / SEARCH
@app.get("/names", response_model=list[PersonResponseSchema])
def retrieve_names(q: str | None = Query(default=None)):
    if q:
        return [
            item for item in data_list
            if item["name"].lower() == q.lower()
        ]

    return data_list


# READ ONE
@app.get("/names/{name_id}", response_model=PersonResponseSchema)
def get_name(name_id: int = Path(gt=0)):
    for item in data_list:
        if item["id"] == name_id:
            return item

    raise HTTPException(
        status_code=404,
        detail="Object Not Found!"
    )


# UPDATE
@app.put("/names/{name_id}", response_model=PersonResponseSchema)
def update_name(person: PersonUpdateSchema, name_id: int):
    for item in data_list:
        if item["id"] == name_id:
            item["name"] = person.name
            return item

    raise HTTPException(
        status_code=404,
        detail="Object Not Found!"
    )


# DELETE
@app.delete("/names/{name_id}")
def delete_name(name_id: int):
    for item in data_list:
        if item["id"] == name_id:
            data_list.remove(item)
            return {"message": "Object deleted successfully"}

    raise HTTPException(
        status_code=404,
        detail="Object Not Found!"
    )