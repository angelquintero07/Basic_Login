from pydantic import BaseModel, EmailStr, Field

# --------- CREAR USUARIO ---------
class UsuarioCreate(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    correo: EmailStr
    password: str = Field(..., min_length=6)

# --------- LOGIN ---------
class UsuarioLogin(BaseModel):
    correo: EmailStr
    password: str

# --------- TOKEN ---------
class Token(BaseModel):
    access_token: str
    token_type: str
