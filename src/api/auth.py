from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from sqlalchemy.exc import IntegrityError
from starlette import status

from src.api.dependencies import DBDep, UserIdDep
from src.schemas.users import UserAdd, UserRequestAdd
from src.services.auth import AuthService

router = APIRouter(prefix="/auth", tags=["Авторизация и аутентификация"])

auth_service = AuthService()


@router.post("/register")
async def register_user(
    db: DBDep,
    data: UserRequestAdd,
):
    new_user_data = UserAdd(
        email=data.email,
        hashed_password=auth_service.hash_password(data.password),
    )

    try:
        user = await db.users.add(new_user_data)
        await db.session.commit()
    except IntegrityError as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"status": "ok", "data": user}


@router.post("/login")
async def login_user(
    db: DBDep,
    data: UserRequestAdd,
    response: Response,
):

    user = await db.users.get_user_with_hashed_password(
        email=data.email,
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Пользователь с таким email не зарегистрирован",
        )

    if not auth_service.verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный пароль",
        )

    access_token = auth_service.create_access_token(
        data={
            "user_id": user.id,
            "email": user.email,
        }
    )
    response.set_cookie("access_token", access_token, httponly=True)
    return {"access_token": access_token}


@router.post("/logout")
async def logout_user(response: Response):
    response.delete_cookie("access_token")
    return {"status": "ok"}


@router.get("/me")
async def get_me(db: DBDep, user_id: UserIdDep):
    user = await db.users.get_one_or_none(id=user_id)
    return user
