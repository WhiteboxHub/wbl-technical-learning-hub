"""Authentication, token issuance, and request header/cookie/form examples."""

from fastapi import APIRouter, Cookie, Depends, Form, Header, HTTPException, Response, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies.auth import (
    create_access_token,
    get_current_user,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import Token, UserRegister, UserResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new student account",
)
def register_user(payload: UserRegister, db: Session = Depends(get_db)) -> User:
    """Create a new user account with the default 'student' role."""
    existing = db.scalar(select(User).where(User.email == payload.email))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with email '{payload.email}' already exists",
        )
    user = User(
        email=payload.email,
        full_name=payload.full_name,
        hashed_password=hash_password(payload.password),
        role="student",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/login", response_model=Token, summary="Obtain a JWT access token")
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
) -> Token:
    """Authenticate using OAuth2 form data (username=email, password) and issue a JWT."""
    user = db.scalar(select(User).where(User.email == form_data.username))
    if user is None or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token(subject=user.email, role=user.role)
    return Token(access_token=token)


@router.get("/me", response_model=UserResponse, summary="Get current authenticated user")
def read_current_user(current_user: User = Depends(get_current_user)) -> User:
    """Return the profile of the currently authenticated user."""
    return current_user


@router.post("/preferences", summary="Store client preferences via Form, Header, and Cookie")
def update_preferences(
    response: Response,
    theme: str = Form(default="light"),
    x_client_version: str | None = Header(default=None),
    preferred_page_size: str | None = Cookie(default="10"),
) -> dict[str, str | None]:
    """Demonstrate Form data, custom Header inspection, and Cookie reading/writing."""
    response.set_cookie(key="preferred_page_size", value=preferred_page_size or "10", httponly=True)
    return {
        "theme": theme,
        "client_version": x_client_version or "unspecified",
        "preferred_page_size": preferred_page_size or "10",
    }
