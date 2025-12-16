from typing import Optional
from fastapi import FastAPI,Response,status,HTTPException,Depends
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from .models import Post
from .database import engine,SessionLocal,get_db

# create tables
Post.metadata.create_all(bind=engine)



app = FastAPI()



class Post(BaseModel):
    title:str
    content:str
    published:bool = True


while True:
    try:
        conn = psycopg2.connect(
            host='localhost',
            dbname='fastapi_db',
            user='Ayush',
            password='Ayush@123',
            cursor_factory=RealDictCursor
        )
        cursor = conn.cursor()
        print("Database connected successfully")
        break
    except Exception as error:
        print("connecting to database failed")
        print("Error:", error)
        time.sleep(2)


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

@app.get("/sqlalchemy")
async def sqlaclhemy(db:Session = Depends(get_db)):
    return {"status":"success"}



@app.get("/posts")
async def get_posts():
    cursor.execute(""" SELECT * FROM posts """)
    posts = cursor.fetchall()
    print(posts)
    return {"data":posts}

@app.post("/posts",status_code=status.HTTP_201_CREATED)
async def createPost(new_post:Post):  # we can retireve the data with the help of pydantic model if we convert the data into dictionary we can use new_post.dict()
    cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s, %s, %s) RETURNING * """,(new_post.title,new_post.content,new_post.published))
    posts = cursor.fetchone()
    conn.commit()
    return {"data": posts }  # returning the pydantic model directly

@app.get("/posts/{id}")
async def get_post(id:int):
    cursor.execute(""" SELECT * FROM posts WHERE id = %s """,(id,))
    post = cursor.fetchone()
    if post is not None:
        return {"post_detail": post}  # Return the found post

    # for post in my_posts:
    #     if post['id'] == id:
    #         return {"post_detail": post}
        
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

@app.put("/posts/{id}")
async def update_post(id:int,post:Post):
    cursor.execute(""" UPDATE posts SET title = %s , content = %s , published = %s WHERE id = %s RETURNING * """,(post.title,post.content,post.published,id,))
    update_post = cursor.fetchone()
    conn.commit()
    if update_post is not None:
        return {"data":update_post}

    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

@app.delete("/posts/{id}")
async def post_delete(id:int):

    cursor.execute(""" DELETE FROM posts WHERE id = %s RETURNING * """,(id,))
    deleted_post = cursor.fetchone()
    if deleted_post is not None:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    # for index, post in enumerate(my_posts):
    #     if post['id'] == id:
    #         deleted = my_posts.pop(index)
    #         return Response(status_code=status.HTTP_204_NO_CONTENT)
            
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )


