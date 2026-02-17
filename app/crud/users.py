from sqlalchemy.orm import Session
from app.models.users import User


def register(db:Session,new_user:User):
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    
    return new_user

def get_by_id(db:Session,user_id:int):
    return db.query(User).filter(User.id==user_id).first()

def get_email(db:Session,email:str):
    return db.query(User).filter(User.email==email).first()

def get_all(db:Session):
  return db.query(User).all()