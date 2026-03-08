async def createUser(body):
    return {"message":"successfully created","data":body}
async def updateUser(body,id):
    return {"message":"successfully updated","data":body,"id":id}
async def getUser():
    return {"message":"successfully fetched"}
async def deleteUser(id):
    return {"message":"successfully deleted","id":id}
    