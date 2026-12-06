from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Supplier

router = APIRouter()


# POST - Create Supplier
@router.post("/suppliers")
def create_supplier(data=Body(), db: Session = Depends(get_db)):

    supplier = Supplier(
        name=data["name"],
        email=data["email"],
        phone=data["phone"],
        address=data["address"]
    )

    db.add(supplier)
    db.commit()
    db.refresh(supplier)

    return {
        "message": "Supplier created successfully",
        "data": supplier
    }


# GET - Get All Suppliers
@router.get("/suppliers")
def get_suppliers(db: Session = Depends(get_db)):

    suppliers = db.query(Supplier).all()

    return {
        "message": "All suppliers",
        "data": suppliers
    }


# GET - Get Single Supplier
@router.get("/suppliers/{supplier_id}")
def get_supplier(supplier_id: int, db: Session = Depends(get_db)):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    return {
        "message": "Supplier details",
        "data": supplier
    }


# PUT - Update Supplier
@router.put("/suppliers/{supplier_id}")
def update_supplier(supplier_id: int, data=Body(), db: Session = Depends(get_db)):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    supplier.name = data["name"]
    supplier.email = data["email"]
    supplier.phone = data["phone"]
    supplier.address = data["address"]

    db.commit()
    db.refresh(supplier)

    return {
        "message": "Supplier updated successfully",
        "data": supplier
    }


# DELETE - Delete Supplier
@router.delete("/suppliers/{supplier_id}")
def delete_supplier(supplier_id: int, db: Session = Depends(get_db)):

    supplier = db.query(Supplier).filter(
        Supplier.id == supplier_id
    ).first()

    if supplier is None:
        raise HTTPException(status_code=404, detail="Supplier not found")

    db.delete(supplier)
    db.commit()

    return {
        "message": "Supplier deleted successfully"
    }