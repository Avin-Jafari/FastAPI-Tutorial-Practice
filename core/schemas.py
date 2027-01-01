#Validation with Pydantic
#Serialization with Pydantic

from pydantic import BaseModel,field_validator , Field
from typing import Optional,Union

#for validation with AI : 
class User(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    age: int = Field(gt=0, lt=100)
    optional_field : Optional[str] #can be string or None
    union_field :Union[str,int] #Can be int or str
class User(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def check_name(cls, value):
        if not value[0].isupper():
            raise ValueError("Name must start with uppercase")

        return value


class BasePersonSchema(BaseModel):
    name : str
    @field_validator
    def validate_name(cls,value):
        if len(value) > 32 :
            raise ValueError ("name must not exceed 32 characters")
        if not value.isalpha():
            raise ValueError ("Name must contain only alphabetic characters")
        return value

class PersonCreateSchema(BaseModel):
    name : str
class PersonResponseSchema(BaseModel):
    id : int
    name : str
class PersonUpdateSchema(BaseModel):
    name : str