from ast import mod
from app.routers import votes
from ..import models ,schema
from .import token
from typing import List, Optional
from fastapi import Response,status,HTTPException,Depends,APIRouter
from ..database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/votes",
    tags=['VOTES']
)

@router.post("/",status_code=status.HTTP_201_CREATED)
async def votes(vote:schema.Vote,db:Session = Depends(get_db),user_id:int = Depends(token.get_current_user)):

    userExist = db.query(models.User).filter(models.User.id == user_id).first()
    if userExist is None:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"User not found"
        )
    PostExist = db.query(models.Post).filter(models.Post.id==vote.post_id).first()
    if PostExist is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"Post not exist")
    

    vote_query = db.query(models.Votes).filter(models.Votes.post_id==vote.post_id,models.Votes.user_id==user_id)
    found_vote = vote_query.first()




    if(vote.dir==1):
        if found_vote is not None:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user already vote the post")
        vote_add = models.Votes(post_id=vote.post_id,user_id=user_id)
        db.add(vote_add)
        db.commit()
        # db.refresh()
    else:
        if found_vote is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"Vote not exist")
        
        vote_query.delete(synchronize_session=False)
        db.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)