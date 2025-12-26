from pickle import TRUE
from sqlalchemy import TIMESTAMP, Boolean, Column, ForeignKey, Integer, String, text
from sqlalchemy.orm import relationship
from .database import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True,nullable=False)
    title = Column(String,nullable=False)
    content = Column(String,nullable=False)
    published = Column(Boolean,server_default='True',nullable=False)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    owner_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    owner = relationship("User", back_populates="posts")


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True,nullable=False)
    email = Column(String,nullable=False,unique=True)
    name = Column(String,nullable=True)
    password = Column(String,nullable=False)
    phone_no = Column(String(20),nullable=True)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    posts = relationship(
        "Post",
        back_populates="owner",
        cascade="all, delete"
    )


class Votes(Base):
    __tablename__ = "votes"
    post_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    user_id = Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)



    