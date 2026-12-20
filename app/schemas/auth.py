from pydantic import BaseModel, Field


class UserRegister(BaseModel):
    email: str = Field(min_length=3)
    full_name: str = Field(min_length=2)
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    email: str
    full_name: str
