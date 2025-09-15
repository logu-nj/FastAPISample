from pydantic import BaseModel,field_validator

class User(BaseModel):
    username: str
    password: str
    id: int = 0

    @field_validator('password')
    @classmethod
    def check_password(cls, value: str):
        if len(value) < 6:
            raise ValueError('Password must be at least 6 characters')
        return  value