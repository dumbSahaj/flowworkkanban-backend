from pydantic import BaseModel

class UserSchema(BaseModel):
    name:str
    username:str
    enc_password:str
    email:str
    profession:str

class UserResponse(BaseModel):
    name:str
    username:str
    email:str
    profession:str
    id:int

class LoginSchema(BaseModel):
    username:str
    enc_password:str