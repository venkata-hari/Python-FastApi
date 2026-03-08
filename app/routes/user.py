from fastapi import APIRouter, HTTPException
from app.models.dto import Dto
from app.services.user_service import createUser ,updateUser,deleteUser
router=APIRouter()

@router.post('/create')
async def create(body:Dto):
  try:
      result = await createUser(body) 
      return result
  except:
      raise HTTPException('Internal server error')

@router.patch("/update/{id}")
async def update_item(id: int, item:Dto):
    try:
      result = await updateUser(body,id) 
      return result
    except:
      raise HTTPException(status_code=400,detail='Internal server error')

@router.delete("/delete/{id}")
async def deleteUser(id:int):
   try:
      result = await deleteUser(id) 
      return result
   except:
      raise HTTPException(status_code=400,detail='Internal server error')
