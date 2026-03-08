from pydantic import BaseModel, conint, constr
class Dto(BaseModel):
    name:constr(min_length=3)
    age: conint(ge=10)
