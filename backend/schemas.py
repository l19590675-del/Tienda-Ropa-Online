from pydantic import BaseModel,EmailStr,Field
from datetime import datetime
from typing import Optional
class UserBase(BaseModel):
    nombre:str=Field(min_length=2); email:EmailStr; rol:str="usuario"
class UserCreate(UserBase): contraseña:str=Field(min_length=8,max_length=72)
class UserOut(UserBase):
    id:int
    class Config: from_attributes=True
class Login(BaseModel):
    email:EmailStr; contraseña:str=""; rol:Optional[str]=None
class Token(BaseModel): access_token:str; token_type:str; user:UserOut
class ProductBase(BaseModel):
    nombre:str=Field(min_length=2); precio:float=Field(gt=0); talla:str=Field(min_length=1); color:str=Field(min_length=2); categoria:str=Field(min_length=2); descripcion:Optional[str]=""; imagen:Optional[str]=""; stock:int=Field(ge=0)
class ProductCreate(ProductBase): pass
class ProductOut(ProductBase):
    id:int
    class Config: from_attributes=True
class OrderBase(BaseModel):
    cliente:str=Field(min_length=2); usuario_id:Optional[int]=None; productos:str=Field(min_length=2); subtotal:float=Field(ge=0); impuestos:float=Field(ge=0); total:float=Field(gt=0); estado:str="pendiente"; metodo_pago:str="efectivo"
class OrderCreate(OrderBase): pass
class OrderOut(OrderBase):
    id:int; fecha:datetime
    class Config: from_attributes=True
