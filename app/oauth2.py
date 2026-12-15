from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession

from . import models, schemas
from .config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY
from .database import get_db

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def _credentials_exception() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db),
) -> models.User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise _credentials_exception()
        token_data = schemas.TokenData(id=int(user_id))
    except (JWTError, ValueError):
        raise _credentials_exception()

    user = await db.get(models.User, token_data.id)
    if user is None:
        raise _credentials_exception()
    return user


async def get_current_admin(
    current_user: models.User = Depends(get_current_user),
) -> models.User:
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required",
        )
    return current_user




# from jose import JWTError, jwt
# from datetime import datetime, timedelta,timezone
# from . import schemas
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from .config import SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp":expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY,algorithm=ALGORITHM)
#     return encoded_jwt


# def verify_access_token(token:str,credential_exception):
#     try:
#         payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITHM)
#         id:int = payload.get("user_id")
#         if id is None:
#             raise credential_exception
#         token_data = schemas.TokenData(id=id)
#     except JWTError:
#         raise credential_exception
#     return token_data

# def get_current_user(token : str = Depends(oauth2_scheme)):
#     credential_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate the crendentials",
#         headers={"WWW-Authenticate":"Bearer"}
#     )
#     return verify_access_token(token, credential_exception)

