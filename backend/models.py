from sqlalchemy import Column,Integer,String,Float,DateTime,ForeignKey,Text
from sqlalchemy.sql import func
from database import Base
class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,index=True)
    nombre=Column(String(100),nullable=False)
    email=Column(String(120),unique=True,index=True,nullable=False)
    contraseña=Column(String(255),nullable=False)
    rol=Column(String(20),default="usuario")
class Product(Base):
    __tablename__="products"
    id=Column(Integer,primary_key=True,index=True)
    nombre=Column(String(120),nullable=False)
    precio=Column(Float,nullable=False)
    talla=Column(String(50),nullable=False)
    color=Column(String(50),nullable=False)
    categoria=Column(String(80),nullable=False,default="General")
    descripcion=Column(Text,nullable=True)
    imagen=Column(Text,nullable=True)
    stock=Column(Integer,nullable=False)
class Order(Base):
    __tablename__="orders"
    id=Column(Integer,primary_key=True,index=True)
    cliente=Column(String(120),nullable=False)
    usuario_id=Column(Integer,ForeignKey("users.id"),nullable=True)
    productos=Column(Text,nullable=False)
    subtotal=Column(Float,nullable=False,default=0)
    impuestos=Column(Float,nullable=False,default=0)
    total=Column(Float,nullable=False)
    estado=Column(String(30),default="pendiente")
    metodo_pago=Column(String(50),default="efectivo")
    fecha=Column(DateTime(timezone=True),server_default=func.now())
