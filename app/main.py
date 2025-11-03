
from typing import Optional
from fastapi import FastAPI,Response,status,HTTPException
from pydantic import BaseModel
from random import randrange

app = FastAPI()

class Post(BaseModel):
    title:str
    content:str
    published:bool = True
    rating:Optional[int] = None

my_posts =[
    {"title":"title of post 1 ",
     "content":"content of post 1",
     "id":1
    },
    {
        "title":"title of post 2",
        "content":"content of post 2",
        "id":2
    }
]

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/posts")
async def get_posts():
    return {"data":my_posts}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
async def createPost(new_post:Post):  # we can retireve the data with the help of pydantic model if we convert the data into dictionary we can use new_post.dict()
    print(new_post)
    dict_post = new_post.model_dump()
    dict_post['id'] = randrange(0,1000000)
    my_posts.append(dict_post)
    print(dict_post)
    return {"data": dict_post}  # returning the pydantic model directly

@app.get("/posts/{id}")
async def get_post(id:int):
    for post in my_posts:
        if post['id'] == id:
            return {"post_detail": post}
        
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

@app.delete("/posts/{id}")
async def post_delete(id:int):
    for index, post in enumerate(my_posts):
        if post['id'] == id:
            deleted = my_posts.pop(index)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
            
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )


