from fastapi import APIRouter, HTTPException

from trialforge import auth, models
from trialforge.schemas import LoginRequest, LoginResponse

router = APIRouter()


@router.post("/auth/login", response_model=LoginResponse)
def login(body: LoginRequest):
    user = models.store.get_user(body.username)
    if user is None or user.password != body.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.issue_token(user.username)
    return LoginResponse(token=token, role=user.role)
