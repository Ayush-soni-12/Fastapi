from typing import Optional,List
from urllib.parse import scheme_chars
from fastapi import FastAPI,Response,status,HTTPException,Depends
from pydantic import BaseModel
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session

from app.routers import auth
# from .models import Post
from . import models , schema,utils
from .database import engine,SessionLocal,get_db
from .routers import post , user,auth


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


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)

# my_posts =[
#     {"title":"title of post 1 ",
#      "content":"content of post 1",
#      "id":1
#     },
#     {
#         "title":"title of post 2",
#         "content":"content of post 2",
#         "id":2
#     }
# ]

# @app.get("/")
# async def read_root():
#     return {"Hello": "World"}

# @app.get("/sqlalchemy")
# def sqlaclhemy(db:Session = Depends(get_db)):
   
#     post = db.query(models.Post).all()
    
#     return {"data":post}


