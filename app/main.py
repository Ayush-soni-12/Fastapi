from fastapi import FastAPI
# import psycopg2
# from psycopg2.extras import RealDictCursor
# import time
# from .models import Post
from . import models 
from .database import engine
from .routers import post , user,auth,votes
from .config import settings


# create tables
models.Post.metadata.create_all(bind=engine)
models.User.metadata.create_all(bind=engine)
models.Votes.metadata.create_all(bind=engine)



app = FastAPI()






# while True:
#     try:
#         conn = psycopg2.connect(
#             host='localhost',
#             dbname='fastapi_db',
#             user='Ayush',
#             password='Ayush@123',
#             cursor_factory=RealDictCursor
#         )
#         cursor = conn.cursor()
#         print("Database connected successfully")
#         break
#     except Exception as error:
#         print("connecting to database failed")
#         print("Error:", error)
#         time.sleep(2)


app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(votes.router)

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


