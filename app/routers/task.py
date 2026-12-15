from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .. import models, oauth2, schemas
from ..database import get_db

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def _task_query(task_id: int, current_user: models.User):
    stmt = select(models.Task).where(models.Task.id == task_id)
    if not current_user.is_admin:
        stmt = stmt.where(models.Task.user_id == current_user.id)
    return stmt


async def _get_task_or_404(
    task_id: int,
    db: AsyncSession,
    current_user: models.User,
) -> models.Task:
    task = await db.scalar(_task_query(task_id, current_user))
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found",
        )
    return task


@router.get("/", response_model=list[schemas.TaskRead])
async def list_tasks(
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
    priority: schemas.Priority | None = Query(default=None),
    active: bool | None = Query(default=None),
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    stmt = select(models.Task)

    if not current_user.is_admin:
        stmt = stmt.where(models.Task.user_id == current_user.id)
    if priority is not None:
        stmt = stmt.where(models.Task.priority == priority)
    if active is not None:
        stmt = stmt.where(models.Task.active.is_(active))

    stmt = stmt.order_by(models.Task.id).limit(limit).offset(offset)
    tasks = await db.scalars(stmt)
    return tasks.all()


@router.get("/{task_id}", response_model=schemas.TaskRead)
async def get_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
):
    return await _get_task_or_404(task_id, db, current_user)


@router.post("/", response_model=schemas.TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    payload: schemas.TaskCreate,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
):
    task = models.Task(**payload.model_dump(), user_id=current_user.id)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    return task


@router.patch("/{task_id}", response_model=schemas.TaskRead)
async def update_task(
    task_id: int,
    payload: schemas.TaskUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
):
    task = await _get_task_or_404(task_id, db, current_user)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(task, field, value)

    await db.commit()
    await db.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: models.User = Depends(oauth2.get_current_user),
):
    task = await _get_task_or_404(task_id, db, current_user)
    await db.delete(task)
    await db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)




# from .. import schemas
# from fastapi import APIRouter,Response, HTTPException,status, Depends
# from ..database import get_db
# from sqlalchemy.orm import Session
# from .. import models
# from .. import oauth2

# router = APIRouter(
#     prefix="/task",
#     tags=['Task']
# )

# @router.get('/',response_model=list[schemas.task])
# def getTask(db: Session = Depends(get_db), user_id : int = Depends(oauth2.get_current_user)):
#     tasks = db.query(models.Task).filter(models.Task.user_id==user_id.id).all()
#     return tasks


# @router.post('/post',status_code=status.HTTP_201_CREATED)
# def createTask(task:schemas.task,db:Session = Depends(get_db), user_id : int = Depends(oauth2.get_current_user)):
#     new_task = models.Task(**task.model_dump(),user_id = user_id.id)

#     db.add(new_task)
#     db.commit()
#     db.refresh(new_task)

#     return new_task

# @router.delete('/delete/{id}')
# def deleteTask(id : int, db:Session = Depends(get_db), user_id : int = Depends(oauth2.get_current_user)):
#     task_query = db.query(models.Task).filter(models.Task.id==id,models.Task.user_id==user_id.id)
#     if task_query.first() is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="the task with id is not available"
#         )
#     task_query.delete(synchronize_session=False)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

    

# @router.patch('/update/{id}')
# def updateTask(id:int,updated_task:schemas.task, db:Session = Depends(get_db),user_id : int = Depends(oauth2.get_current_user)):
#     task_query = db.query(models.Task).filter(models.Task.id==id,models.Task.user_id == user_id.id)
#     task = task_query.first()
#     if task is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"post with id: {id} does not exist"
#     )

#     task_query.update(updated_task.model_dump(),synchronize_session=False)
#     db.commit()

#     return task_query.first()
