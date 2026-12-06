from fastapi import FastAPI
from database import engine, Base
import models
from routers import categories

from routers import products,suppliers,stock

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(products.router)
app.include_router(categories.router)
app.include_router(suppliers.router)
app.include_router(stock.router)



@app.get("/")
def home():
    return {
        "message": "Inventory Management System API"
    }