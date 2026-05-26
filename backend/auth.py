from datetime import datetime,timedelta,timezone
from jose import jwt,JWTError
from passlib.context import CryptContext
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from dotenv import load_dotenv
import os
from database import get_db
from models import User
load_dotenv()
SECRET_KEY=os.getenv("SECRET_KEY","cambia_esta_clave_secreta"); ALGORITHM=os.getenv("ALGORITHM","HS256"); MIN=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","60"))
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")
def hash_password(p): return pwd_context.hash(p[:72])
def verify_password(p,h): return pwd_context.verify(p[:72],h)
def create_access_token(data):
    d=data.copy(); d.update({"exp":datetime.now(timezone.utc)+timedelta(minutes=MIN)}); return jwt.encode(d,SECRET_KEY,algorithm=ALGORITHM)
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    exc=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Token inválido o expirado",headers={"WWW-Authenticate":"Bearer"})
    try:
        email=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM]).get("sub")
        if not email: raise exc
    except JWTError: raise exc
    user=db.query(User).filter(User.email==email).first()
    if not user: raise exc
    return user
