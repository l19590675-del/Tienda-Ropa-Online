from fastapi import FastAPI,Depends,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import Base,engine,get_db
from models import User,Product,Order
from schemas import *
from auth import hash_password,verify_password,create_access_token,get_current_user
Base.metadata.create_all(bind=engine)
app=FastAPI(title="API Tienda de Ropa Online")
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])
@app.get("/")
def home(): return {"message":"API funcionando"}
@app.post("/auth/register",response_model=UserOut)
def register(user:UserCreate,db:Session=Depends(get_db)):
    if db.query(User).filter(User.email==user.email).first(): raise HTTPException(400,"El email ya está registrado")
    u=User(nombre=user.nombre,email=user.email,rol=user.rol,contraseña=hash_password(user.contraseña)); db.add(u); db.commit(); db.refresh(u); return u
@app.post("/auth/login",response_model=Token)
def login(data:Login,db:Session=Depends(get_db)):
    u=db.query(User).filter(User.email==data.email).first()
    if not u or not verify_password(data.contraseña,u.contraseña): raise HTTPException(401,"Correo o contraseña incorrectos")
    if data.rol and u.rol!=data.rol: raise HTTPException(403,f"No tienes acceso como {data.rol}")
    return {"access_token":create_access_token({"sub":u.email,"rol":u.rol}),"token_type":"bearer","user":u}
@app.post("/auth/recover")
def recover(data:Login): return {"message":"Si el correo existe, se enviaron instrucciones"}
@app.get("/auth/me",response_model=UserOut)
def me(current_user:User=Depends(get_current_user)): return current_user
@app.get("/stats")
def stats(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    orders=db.query(Order).all(); total=sum(o.total for o in orders)
    return {"usuarios":db.query(User).count(),"productos":db.query(Product).count(),"pedidos":len(orders),"ventas":total,"ventas_por_mes":[1200,1800,1500,2600,3200,4100],"pedidos_por_estado":{e:db.query(Order).filter(Order.estado==e).count() for e in ["pendiente","en proceso","enviado","completado","cancelado"]}}
@app.get("/users",response_model=list[UserOut])
def users(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)): return db.query(User).all()
@app.post("/products",response_model=ProductOut)
def create_product(product:ProductCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    p=Product(**product.model_dump()); db.add(p); db.commit(); db.refresh(p); return p
@app.get("/products",response_model=list[ProductOut])
def get_products(db:Session=Depends(get_db)): return db.query(Product).all()
@app.put("/products/{id}",response_model=ProductOut)
def update_product(id:int,product:ProductCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    p=db.query(Product).filter(Product.id==id).first();
    if not p: raise HTTPException(404,"Producto no encontrado")
    for k,v in product.model_dump().items(): setattr(p,k,v)
    db.commit(); db.refresh(p); return p
@app.delete("/products/{id}")
def delete_product(id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    p=db.query(Product).filter(Product.id==id).first();
    if not p: raise HTTPException(404,"Producto no encontrado")
    db.delete(p); db.commit(); return {"message":"Producto eliminado"}
@app.post("/orders",response_model=OrderOut)
def create_order(order:OrderCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    o=Order(**order.model_dump()); db.add(o); db.commit(); db.refresh(o); return o
@app.get("/orders",response_model=list[OrderOut])
def get_orders(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)): return db.query(Order).order_by(Order.id.desc()).all()
@app.put("/orders/{id}",response_model=OrderOut)
def update_order(id:int,order:OrderCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    o=db.query(Order).filter(Order.id==id).first();
    if not o: raise HTTPException(404,"Pedido no encontrado")
    for k,v in order.model_dump().items(): setattr(o,k,v)
    db.commit(); db.refresh(o); return o
@app.delete("/orders/{id}")
def delete_order(id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    o=db.query(Order).filter(Order.id==id).first();
    if not o: raise HTTPException(404,"Pedido no encontrado")
    db.delete(o); db.commit(); return {"message":"Pedido eliminado"}
