from fastapi import APIRouter

router = APIRouter()

user = ["aniket","om"]

@router.get("/list")
def list():
    return user


@router.get("/all/{anything:path}")
def list():
    return user