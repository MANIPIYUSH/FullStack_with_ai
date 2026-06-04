from pydantic import BaseModel, ConfigDict, EmailStr


class UserCreate(BaseModel):
    name: str
    age: int
    email: EmailStr
    phone: str
    city: str


class UserUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    email: EmailStr | None = None
    phone: str | None = None
    city: str | None = None


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    email: str | None = None
    phone: str | None = None
    city: str | None = None
