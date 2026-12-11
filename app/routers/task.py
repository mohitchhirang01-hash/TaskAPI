from contextlib import nullcontext
from .. import schemas
from fastapi import APIRouter,Response, HTTPException,status

router = APIRouter(
    prefix="/task",
    tags=['Task']
)

@router.get('/',response_model=list[schemas.task])
def getTask():
    raise HTTPException(
        status_code=status.HTTP_100_CONTINUE,
        detail=f"here is your all tasks"
    )
    return nullcontext

@router.post('/post',status_code=status.HTTP_201_CREATED)
def createTask():
    return "post cretaed"

@router.delete('/delete')
def deleteTask():
    return "task deleted"

@router.patch('/update')
def updateTask():
    return "task updated"
