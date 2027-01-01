from pydantic import BaseModel,field_validator , Field ,EmailStr
class User(BaseModel) :
    name : str
    email : EmailStr
    account_id : int
user = User(name ="AJ",email="avinjafari86@gmail.com",account_id=2)    
user.model_dump() # as a dictionary(.dict is deprecated)
print(type(user))