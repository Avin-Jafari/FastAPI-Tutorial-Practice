from fastapi import FastAPI
import random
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
    return {"message" : 'Hello,World!'}
#names (POST(CREATE),GET(RETRIE VE))
@app.post("/names")
def create_name(name:str):
    obj = {"id" : random.randint(6,1000), "name" : name}
    data_list.append(obj)
    return obj

@app.get("/names")
def retrieve_names_list():
    return data_list
#/names/:id (GET(RETRIEVE),PUT/PATCH(UPDATE),DELETE(DELETE))
@app.get("/names/{name_id}")
def retrieve_name_by_id(name_id: int):
    for name in data_list:
        if name["id"] == name_id:
            return name
    return {"error": "Name not found"}

@app.put('/names/{name_id}')
def update_name(name_id: int, name: str):
    for name_obj in data_list:
        if name_obj["id"] == name_id:
            name_obj["name"] = name
            return name_obj
    return {"error": "Name not found"}

@app.delete("/names/{name_id}")
def delete_name(name_id : int):
    for item in data_list :
        if item["id"] == name_id :
            data_list.remove(item)
            return {"message" : "Object deleted Successfully"}
    return {"message" : "Object Not Found"}