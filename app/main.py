from typing import Optional,List
from fastapi import FastAPI,Response,status,HTTPException,Depends
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
# from .models import Post
from . import models , schema,utils
from .database import engine,SessionLocal,get_db



# create tables
models.Post.metadata.create_all(bind=engine)
models.User.metadata.create_all(bind=engine)



app = FastAPI()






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

# @app.get("/sqlalchemy")
# def sqlaclhemy(db:Session = Depends(get_db)):
   
#     post = db.query(models.Post).all()
    
#     return {"data":post}



@app.get("/posts",response_model=List[schema.PostResponse])
async def get_posts(db:Session = Depends(get_db)):
    posts = db.query(models.Post).all()
    print(posts)
    return posts

@app.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schema.PostResponse)
async def createPost(new_post:schema.PostCreate,db:Session = Depends(get_db)):  # we can retireve the data with the help of pydantic model if we convert the data into dictionary we can use new_post.dict()
    # cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s, %s, %s) RETURNING * """,(new_post.title,new_post.content,new_post.published))
    # posts = cursor.fetchone()
    # conn.commit()
    # posts = models.Post(title = new_post.title,content = new_post.content,published = new_post.published) suppose if we have mulitple columns then how we insert it instead using post.title etc we use python dictionay
    posts = models.Post(**new_post.model_dump())
    db.add(posts)
    db.commit()
    db.refresh(posts)
    return posts   # returning the pydantic model directly
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s """,(id,))
    # post = cursor.fetchone()
@app.get("/posts/{id}",response_model=schema.PostResponse)
async def get_post(id:int,db:Session = Depends(get_db)):
    # cursor.execute(""" SELECT * FROM posts WHERE id = %s """,(id,))
    # post = cursor.fetchone()
    post = db.query(models.Post).filter(models.Post.id == id).first()
    # print(post)
    if post is not None:
        return  post  # Return the found post

    # for post in my_posts:
    #     if post['id'] == id:
    #         return {"post_detail": post}
        
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

@app.put("/posts/{id}",response_model=schema.PostResponse)
async def update_post(id:int,post:schema.PostCreate,db:Session = Depends(get_db)):
    # cursor.execute(""" UPDATE posts SET title = %s , content = %s , published = %s WHERE id = %s RETURNING * """,(post.title,post.content,post.published,id,))
    # update_post = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id==id)
    update_post = post_query.first()
    if update_post is not None:
        post_query.update(post.model_dump(),synchronize_session=False)
        db.commit()
        return post_query.first()

    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

@app.delete("/posts/{id}")
async def post_delete(id:int,status_code = status.HTTP_204_NO_CONTENT,db:Session = Depends(get_db)):

    # cursor.execute(""" DELETE FROM posts WHERE id = %s RETURNING * """,(id,))
    # deleted_post = cursor.fetchone()
    deleted_post = db.query(models.Post).filter(models.Post.id == id)
    if deleted_post.first() is not None:
        deleted_post.delete(synchronize_session=False)
        db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    # for index, post in enumerate(my_posts):
    #     if post['id'] == id:
    #         deleted = my_posts.pop(index)
    #         return Response(status_code=status.HTTP_204_NO_CONTENT)
            
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )


@app.post("/users",status_code=status.HTTP_201_CREATED,response_model=schema.UserResponse)
async def createUser(new_user:schema.UserCreate,db:Session = Depends(get_db)):

    # hash the password in database

    hashedPassword = utils.hashed_password(new_user.password)
    new_user.password = hashedPassword

    user = models.User(**new_user.model_dump())
    db.add(user)
    db.commit()
    db.refresh

    return user
