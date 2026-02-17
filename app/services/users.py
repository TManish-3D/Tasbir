from ..crud.users import get_email,get_by_id,register,get_all
from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from app.core.security import hash_password,verify_password
from app.models.users import User
from app.core.jwt import create_access_token

def register_user(db:Session,username:str,email:str,password:str):
    old_user=get_email(db,email)
    if old_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Email already exists")
    new_user=User(username=username,email=email,password_hash=hash_password(password))
    return register(db,new_user)

def get_user(db:Session):
    users=get_all(db)
    return users

def get_user_only(db:Session,user_id:int):
   user=get_by_id(db,user_id)
   if user is None:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User doesnot exists")
   return user

"""For session based
def login_user(db:Session,email:str,password:str):
    user=get_email(db,email)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Invalid email or password")
    is_valid = verify_password(password, user.password)
    if not is_valid:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    return user
    """
# for JWT token
def login_user(db:Session,email:str,password:str):
    user=get_email(db,email)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid email or password")
    is_valid = verify_password(password, user.password_hash)
    if not is_valid:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    token = create_access_token(data={"sub": str(user.id), "email": user.email})
    return {"access_token": token, "token_type": "bearer"}
    
    