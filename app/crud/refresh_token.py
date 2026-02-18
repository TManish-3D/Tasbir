from sqlalchemy.orm import Session
from app.models.refresh_token import RefreshToken

def create_refresh_token(db: Session, user_id: int, token: str):
    token_obj = RefreshToken(user_id=user_id, token=token)
    db.add(token_obj)
    db.commit()
    return token_obj

def get_refresh_token(db: Session, token: str):
    return db.query(RefreshToken).filter(RefreshToken.token == token).first()

def revoke_refresh_token(db: Session, token_obj: RefreshToken):
    token_obj.is_revoked = True
    db.commit()
