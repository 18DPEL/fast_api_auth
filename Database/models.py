from Database.database import Base
from sqlalchemy import Column, Integer , String,DateTime
from sqlalchemy.sql import func


class User(Base):

    __tablename__="first_candidate"

    id         =Column(Integer, primary_key=True, index=True,autoincrement=True)
    user_name  =Column(String(100),unique=True,nullable=False, index=True)
    email      =Column(String(255),unique=True,nullable=False,index=True)
    full_name  =Column(String(255),nullable=True)
    hashed_password= Column(String(255),nullable=False)
    create_at=Column(DateTime(timezone=True),server_default=func.now())
    
# print(User())

    


  