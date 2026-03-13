from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import uvicorn

app=FastAPI()

@app.get('/blog')
def index(limit=10,published:bool=False):
    if published:
        return {'data':f'{limit} published blogs from the db'}
    else:
         return {'data':f'{limit}  blogs from the db'}
@app.get('/about')
def about():
    return {'data':{'about page'}}

@app.get('/about/{id}')
def show(id:int):
    return {'data':id}

@app.get('/about/unpublished')
def unpublished():
    return {'data':'unpublished blogs'}

class Blog(BaseModel):
    title:str
    body:str
    published_at:Optional[bool]

@app.post('/blog') 
def create_blog(request:Blog):
    return {'data':f'Blog is created with title as {request.title}'}



# if __name__ == "__main__":
#     uvicorn.run(app,host="127.0.0.1",port=45000)
