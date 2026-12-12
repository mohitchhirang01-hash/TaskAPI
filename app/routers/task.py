from contextlib import nullcontext
from .. import schemas
from fastapi import APIRouter,Response, HTTPException,status, Depends
from ..database import get_db
from sqlalchemy.orm import Session
from .. import models

router = APIRouter(
    prefix="/task",
    tags=['Task']
)

@router.get('/',response_model=list[schemas.task])
def getTask(db: Session = Depends(get_db)):
    tasks = db.query(models.Task).all()
    return tasks


@router.post('/post',status_code=status.HTTP_201_CREATED)
def createTask(task:schemas.task,db:Session = Depends(get_db)):
    new_task = models.Task(**task.model_dump())

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@router.delete('/delete/{id}')
def deleteTask(id : int, db:Session = Depends(get_db)):
    task_query = db.query(models.Task).filter(models.Task.id==id)
    if task_query.first() is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="the task with id is not available"
        )
    task_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

    

@router.patch('/update/{id}')
def updateTask(id:int,updated_task:schemas.task, db:Session = Depends(get_db)):
    task_query = db.query(models.Task).filter(models.Task.id==id)
    task = task_query.first()
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id: {id} does not exist"
    )

    task_query.update(updated_task.model_dump(),synchronize_session=False)
    db.commit()

    return task_query.first()
