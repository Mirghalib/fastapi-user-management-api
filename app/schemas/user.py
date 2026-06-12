from pydantic import BaseModel, Field, EmailStr, field_validator


class UserSchema(BaseModel):
    name : str = Field(min_length=3, max_length=30, examples={"Muhammad Asadullah Ghalib"})
    email : EmailStr = Field(examples=["user@gmail.com"])
    gender : str
    age : int

    @field_validator("gender")
    @classmethod
    def gender_validation(cls,value):
        if value.lower() == "male" or  value.lower() == "female":
            return value.lower()
        else:
            raise ValueError("Gender must be male or female")
        
    @field_validator("email")
    @classmethod
    def email_validation(cls, value):
        if value.endswith("@gmail.com"):
            return value
        else:
            raise ValueError("Email Should be end with @gmail.com")