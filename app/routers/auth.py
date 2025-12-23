from fastapi.security import OAuth2PasswordRequestForm
from ..import models ,schema,utils
from .import token
from typing import List
from fastapi import Response,status,HTTPException,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    tags=["Authentication"]
)

@router.post("/login")
async def userLogin(
    response: Response, 
    userLogin: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db), # <- remove "= None" so FastAPI injects it
):
    user = db.query(models.User).filter(models.User.email == userLogin.username).first()

    if user is None:
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=f"Invalid Credentials"
        )
    hashedPassword = user.password
    
    verifyPassword  = utils.verify_password(userLogin.password,hashedPassword)
    
    if not verifyPassword:
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=f"Invalid Credentials"
        )
    access_token = token.create_access_token(data={"user_id":user.id})

    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,      # HTTPS only
        samesite="lax",   # or "strict"
        max_age=60 * 60   # 1 hour
    )

    return {"access_token":access_token,"token_type":"Bearer"}
