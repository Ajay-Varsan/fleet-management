from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.schemas.user import UserCreate, UserLogin, Token, UserOut
from app.schemas.common import ResponseModel
from app.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=ResponseModel[UserOut], status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    user = AuthService(db).register(data)
    return ResponseModel(message="User registered", data=UserOut.model_validate(user))

@router.post("/login", response_model=ResponseModel[Token])
def login(data: UserLogin, db: Session = Depends(get_db)):
    token, user = AuthService(db).login(data)
    return ResponseModel(message="Login successful", data=Token(access_token=token, user=UserOut.model_validate(user)))
