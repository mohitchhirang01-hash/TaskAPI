from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .. import models, oauth2, schemas
from ..database import get_db

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[schemas.UserRead])
async def list_users(
    db: AsyncSession = Depends(get_db),
    _: models.User = Depends(oauth2.get_current_admin),
):
    users = await db.scalars(select(models.User).order_by(models.User.id))
    return users.all()


@router.get("/{user_id}", response_model=schemas.UserRead)
async def get_user(
    user_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
):
    if not current_user.is_admin and current_user.id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to view this user",
        )

    user = await db.get(models.User, user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )
    return user



# from .. import schemas
# from fastapi import APIRouter,Response, HTTPException,status, Depends
# from ..database import get_db
# from sqlalchemy.orm import Session
# from .. import models
# from ..utils.utils import hash_password

# router = APIRouter(
#     prefix="/user",
#     tags=['User']
# )

# @router.get('/',response_model=list[schemas.user])
# def allUsers(db:Session = Depends(get_db)):
#     users = db.query(models.Users).all()
#     return users

# @router.post('/create',status_code=status.HTTP_201_CREATED)
# def createUser(user:schemas.user,db:Session = Depends(get_db)):
#     new_user = models.Users(**user.model_dump())
#     hashed_password = hash_password(new_user.password)
#     new_user.password = hashed_password
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user

# @router.get('/{id}',response_model=schemas.userdata)
# def getUser(id:int,db:Session= Depends(get_db)):
#     user = db.query(models.Users).filter(models.Users.id == id).first()

#     if not user:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="there is no user with this id"
#         )
#     return user




# # @router.get('/login',status_code=)