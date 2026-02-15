from fastapi import FastAPI


app = FastAPI()


#Path handling of "/"
@app.get("/")
def root():
    return {"message": "FastAPI is running"}


#Path Parameters
# @app.get("/items/{item_id}")
# async def read_item(item_id):
#     return {"item_id":item_id}

#Path Parameters with types
@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return {"item_id of type int":item_id}

#Predefined values
'''if you have a path operation that recieves a path parameter,but you want the possible valid valid path parameter values to be predefined,you can use a standard python Enum'''

from enum import Enum

class ModelName(str, Enum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"
    



@app.get("/models/{model_name}")
async def get_model(model_name : ModelName):
    if model_name is model_name.alexnet:
        return {"model_name":model_name, "message":"Deep Learning FTW!"}
    
    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}
    
    return {"model_name": model_name,"message":"Have some residuals"}
 
 
#Industrial standard way to execute FastAPI :
# uvicorn (Filename):app --reload


