from pydantic import BaseModel, EmailStr, Field, field_validator


class LoginSchema(BaseModel):
    email: EmailStr = Field(..., description="Email is Required!")
    password: str = Field(
        ...,
        min_length=8,
        max_length=50,
        description="Strong password required."
    )

    @field_validator("password")
    def validate_password(cls, value):
        if not any(c.isupper() for c in value):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(c.islower() for c in value):
            raise ValueError("Password must contain at least one lowercase letter")
        if not any(c.isdigit() for c in value):
            raise ValueError("Password must contain at least one number")
        if not any(c in "@$!%*?&" for c in value):
            raise ValueError("Password must contain at least one special character (@$!%*?&)")
        return value
