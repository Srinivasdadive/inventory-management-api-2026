from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Product

router = APIRouter()


# POST - Add Stock
@router.post("/stock/add/{product_id}")
def add_stock(product_id: int, data=Body(), db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    if data["quantity"] <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than zero")

    product.quantity = product.quantity + data["quantity"]

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock added successfully",
        "product_name": product.name,
        "available_stock": product.quantity
    }


# POST - Reduce Stock
@router.post("/stock/reduce/{product_id}")
def reduce_stock(product_id: int, data=Body(), db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    if data["quantity"] <= 0:
        raise HTTPException(status_code=400, detail="Quantity must be greater than zero")

    if product.quantity < data["quantity"]:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    product.quantity = product.quantity - data["quantity"]

    db.commit()
    db.refresh(product)

    return {
        "message": "Stock reduced successfully",
        "product_name": product.name,
        "available_stock": product.quantity
    }


# GET - Check Stock
@router.get("/stock/{product_id}")
def check_stock(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "product_name": product.name,
        "available_stock": product.quantity
    }


# GET - Low Stock Products
@router.get("/low-stock")
def low_stock(db: Session = Depends(get_db)):

    products = db.query(Product).filter(
        Product.quantity < 5
    ).all()

    return {
        "message": "Low stock products",
        "data": products
    }