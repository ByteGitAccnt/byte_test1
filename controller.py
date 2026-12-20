from fastapi import FastAPI , HTTPException , status
from pydantic import BaseModel
from repository import Repository

repo = Repository()
app = FastAPI()
class prodReq(BaseModel):
    name:str
    details:str
    
@app.get("/")
def hello():
    return "hello"

@app.post("/product")
def add(req:prodReq):
    repo.add(name = req.name , details = req.details)
    
@app.get("/products")
def get():
    return repo.get()