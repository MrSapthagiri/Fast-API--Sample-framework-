from fastapi import APIRouter
from service import process_data, create_user
from model import User

router = APIRouter()

@router.get("/process-data")
def process_data_endpoint():
    return process_data()

@router.post("/create-user")
def create_user_endpoint(user: User):
    return create_user(user)