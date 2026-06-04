from sqlalchemy import Column, Integer, String

from database import Base


class AuthUser(Base):

    __tablename__ = "auth_users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
