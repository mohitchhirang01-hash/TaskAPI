from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from . import models, oauth2, schemas
from .database import get_db
from .utils.utils import hash_password, verify_password

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED)
async def register(payload: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    existing = await db.scalar(select(models.User).where(models.User.name == payload.name))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already registered",
        )

    new_user = models.User(
        name=payload.name,
        password=hash_password(payload.password),
    )
    db.add(new_user)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username already registered",
        )

    await db.refresh(new_user)
    return new_user


@router.post("/login", response_model=schemas.Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
):
    user = await db.scalar(
        select(models.User).where(models.User.name == form_data.username)
    )
    if user is None or not verify_password(form_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return {
        "access_token": oauth2.create_access_token({"user_id": user.id}),
        "token_type": "bearer",
    }


@router.get("/me", response_model=schemas.UserRead)
async def read_me(current_user: models.User = Depends(oauth2.get_current_user)):
    return current_user



# from . import schemas
# from fastapi import APIRouter,Response, HTTPException,status, Depends
# from .database import get_db
# from sqlalchemy.orm import Session
# from . import models,oauth2
# from .utils.utils import verify_password


# router = APIRouter(
#     prefix="/auth",
#     tags=['Auth']
# )

# @router.post('/login',status_code=status.HTTP_200_OK)
# def userlogin(user:schemas.userin,db:Session = Depends(get_db)):
#     user_w_id = db.query(models.Users).filter(models.Users.id==user.id).first()

#     if not user_w_id or not verify_password(user.password,user_w_id.password):    #user_w_id.password != user.password
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="unvalid credentials"
#         )

#     access_token = oauth2.create_access_token(data={"user_id":user.id})

#     return {"access_token": access_token, "token_type":"bearer Token"}