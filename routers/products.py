from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Product

router = APIRouter()


@router.post("/products")
def create_product(data=Body(), db: Session = Depends(get_db)):

    product = Product(
        name=data["name"],
        description=data["description"],
        price=data["price"],
        quantity=data["quantity"],
        category_id=data["category_id"],
        supplier_id=data["supplier_id"]
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return {
        "message": "Product created successfully",
        "data": product
    }
@router.get("/products")
def get_products(db: Session = Depends(get_db)):

    products = db.query(Product).all()

    return {
        "message": "All products",
        "data": products
    }
@router.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "message": "Product details",
        "data": product
    }
@router.put("/products/{product_id}")
def update_product(product_id: int, data=Body(), db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = data["name"]
    product.description = data["description"]
    product.price = data["price"]
    product.quantity = data["quantity"]
    product.category_id = data["category_id"]
    product.supplier_id = data["supplier_id"]

    db.commit()
    db.refresh(product)

    return {
        "message": "Product updated successfully",
        "data": product
    }
@router.patch("/products/{product_id}")
def patch_product(product_id: int, data=Body(), db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    for key, value in data.items():
        if key in ["name", "description", "price", "quantity", "category_id", "supplier_id"]:
            setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return {
        "message": "Product partially updated successfully",
        "data": product
    }
@router.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    return {
        "message": "Product deleted successfully"
    }