from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    email = Column(String)
    phone = Column(String)
    city = Column(String)
