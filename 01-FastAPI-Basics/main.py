#Import the FastAPI class from the fastapi library
from fastapi import FastAPI

#Then create an instance of the FastAPI class
app = FastAPI()

#Here we create a basic path operation for the root URL
@app.get("/")
def read_root():
    return {"Hello": "World"}

#In this path operation, we have a path parameter and a query parameter.
#Path parameters are the ones that are in the URL path.
#Query parameters are the ones that are in the URL query string.
@app.get("/items/{item_id}") 
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

