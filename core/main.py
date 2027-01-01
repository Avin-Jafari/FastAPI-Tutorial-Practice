from fastapi import FastAPI,Query,HTTPException,status,Path
app = FastAPI()
#List:
data_list = [
    {"id": 1, "name": "AJ"},
    {"id": 2, "name": "Ava"},
    {"id": 3, "name": "Alex"},
    {"id": 4, "name": "Bob"},
    {"id": 5, "name": "Chris"}
]
name_id = 6

@app.get('/')
def root():
    return {"message" : "Hello!"}

@app.post("/names")
def create_names(name:str,status_code=status.HTTP_201_CREATED):
    global name_id
    obj = {"id" : name_id , "name" : name}
    data_list.append(obj)
    name_id +=1
    return obj

#read all names :
@app.get("/names")
def retrieve_names(q : str | None = Query(default=None)):
    if q :
        return [item for item in data_list if item["name"] == q]
    return data_list
@app.get("/names/{name_id}")
def get_name(name_id : int = Path()):
    for item in data_list:
        if item["id"] == name_id:
            return item

    raise HTTPException(status_code=404, detail="Object Not Found!")
# Update
@app.put("/names/{name_id}")
def update_name(name_id: int, name: Name):
    for item in data_list:
        if item["id"] == name_id:
            item["name"] = name.name
            return item

    raise HTTPException(status_code=404, detail="Object Not Found!")
# Delete
@app.delete("/names/{name_id}")
def delete_name(name_id: int):
    for item in data_list:
        if item["id"] == name_id:
            data_list.remove(item)
            return {"message": "Object deleted successfully"}

    raise HTTPException(status_code=404, detail="Object Not Found!")
