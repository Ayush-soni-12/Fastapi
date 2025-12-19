from ..import models ,schema,utils
from fastapi import status,HTTPException,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/users",
    tags=["USERS"]
)

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schema.UserResponse)
async def createUser(new_user:schema.UserCreate,db:Session = Depends(get_db)):

    # hash the password in database

    hashedPassword = utils.hashed_password(new_user.password)
    new_user.password = hashedPassword

    user = models.User(**new_user.model_dump())
    db.add(user)
    db.commit()
    db.refresh

    return user

@router.get("/{id}",response_model=schema.UserResponse)
async def getUser(id:int,db:Session = Depends(get_db)):
    User = db.query(models.User).filter(models.User.id == id).first()
    # print(post)
    if User is not None:
        return  User  # Return the found post

    # for post in my_posts:
    #     if post['id'] == id:
    #         return {"post_detail": post}
        
    raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail=f"Post with id {id} not found"
    )

    