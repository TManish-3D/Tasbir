from app.database import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import Column,DateTime   ,String,Boolean
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from datetime import datetime


class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String, default="normal_user")
    is_active = Column(Boolean, default=True) 
    created_at=Column(DateTime, default=datetime.utcnow)