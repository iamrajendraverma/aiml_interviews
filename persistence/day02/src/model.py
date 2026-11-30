from pydantic import BaseModel,Field,EmailStr


class Customer(BaseModel):
    id: int
    name: str  = Field(min_length=2,max_length=20)
    city: str
    active:bool =False
    age:int = Field(gt=0, le =45)
    email: EmailStr 