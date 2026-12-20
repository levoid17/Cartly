from fastapi import APIRouter


router = APIRouter()


@router.get("/")
def read_root():
    return {"message": "Welcome to the Cartly API"}


@router.get("/health")
def check_health():
    return {"status": "ok"}
