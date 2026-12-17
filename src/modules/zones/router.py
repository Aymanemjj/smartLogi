from fastapi import APIRouter, status


router = APIRouter()


@router.get(
    "/",
)
def list():
    return