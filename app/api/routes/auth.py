from fastapi import APIRouter, status

from app.schemas.auth import TokenResponse, UserLogin, UserOut, UserRegister


router = APIRouter()


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register(user_data: UserRegister):
    return UserOut(
        id=1,
        email=user_data.email,
        full_name=user_data.full_name,
    )


@router.post("/login", response_model=TokenResponse)
def login(user_data: UserLogin):
    return TokenResponse(access_token="dummy.jwt.token")


@router.get("/me", response_model=UserOut)
def get_current_user():
    return UserOut(
        id=1,
        email="reader@example.com",
        full_name="Demo Reader",
    )
