from ..crud.users import get_email,get_by_id,register,get_all
from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from app.core.security import hash_password,verify_password
from app.models.users import User
from datetime import timedelta
from app.config import settings
from ..crud.refresh_token import create_refresh_token,revoke_refresh_token,get_refresh_token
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
    
#Jwt login

def login_user(db: Session, email: str, password: str):
    user = get_email(db, email)
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )
    refresh_token = create_access_token(
        data={"sub": str(user.id)}
    )

    create_refresh_token(db, user.id, refresh_token)

    return {"access_token": access_token, "refresh_token": refresh_token}

#logout

def logout_user(db: Session, refresh_token: str):
    token_obj = get_refresh_token(db, refresh_token)
    if not token_obj or token_obj.is_revoked:
        raise HTTPException(status_code=400, detail="Invalid refresh token")
    revoke_refresh_token(db, token_obj)
    return {"message": "Logged out successfully"}

def refresh_access_token(db: Session, refresh_token: str):
    token_obj = get_refresh_token(db, refresh_token)
    if not token_obj or token_obj.is_revoked:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    new_access_token = create_access_token(
        data={"sub": str(token_obj.user_id)}
    )
    return {"access_token": new_access_token}