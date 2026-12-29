#FORM
#Body
#Upload File _ multiple files
#test Client
#life span
from fastapi import FastAPI,Query , status,HTTPException , Path ,Form,Body,File,UploadFile
from typing import Optional,Annotated,List
import random
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
app = FastAPI()

#old ways : 
@app.on_event("startup")
async def startup_event():
    print("starting the application")

@app.on_event("shutdown")
async def startup_event():
    print("shutting down the application")

@asynccontextmanager
async def lifespan(app : FastAPI):
    #start the function
    print("Application StartUp")
    yield # این خط اجرای برنامع را به اپلیکیشن میدهد

    print("Application ShutDown")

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
@app.post("/names",status_code=status.HTTP_201_CREATED)
def create_name(name:str = Body(embed=True,example="Ali")):
    obj = {"id" : random.randint(6,1000), "name" : name}
    data_list.append(obj)
    return obj

@app.get("/names")
def retrieve_names_list(q : str | None = Query(alias="search",description="it will be searched with title you provided",example="ali",default=None,max_length=50)):
    if q: 
        return [item for item in data_list if item["name"] == q]
    return data_list

@app.get("/names/{name_id}")
def retrieve_name_by_id(name_id: int = Path(alias="obj_id",title="obj id",description="the id of the name in names_list")):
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
#first format : (not good)
'''
@app.post("/upload_file/")
async def upload_file(file : bytes=File(...)):
    print(file)
    return {"file size" : len(file)}'''
#better way : 

@app.post("/upload_files/")
async def upload_file(file : UploadFile=File(...)):
    content = await file.read()
    print(file.__dict__)
    return {"filename" : file.filename, "content_type" : file.content_type,"file_size" : len(content)}

#for multiple uploading file : 
@app.post("/upload_multiple/")
async def upload_multiple(files : list[UploadFile]):
    return [
        {"filename" : file.filename , "content_type" : file.content_type}
        for file in files
    ]
