from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Category

router = APIRouter()


# POST - Create Category
@router.post("/categories")
def create_category(data=Body(), db: Session = Depends(get_db)):

    category = Category(
        name=data["name"],
        description=data["description"]
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return {
        "message": "Category created successfully",
        "data": category
    }


# GET - Get All Categories
@router.get("/categories")
def get_categories(db: Session = Depends(get_db)):

    categories = db.query(Category).all()

    return {
        "message": "All categories",
        "data": categories
    }


# GET - Get Single Category
@router.get("/categories/{category_id}")
def get_category(category_id: int, db: Session = Depends(get_db)):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    return {
        "message": "Category details",
        "data": category
    }


# PUT - Update Category
@router.put("/categories/{category_id}")
def update_category(category_id: int, data=Body(), db: Session = Depends(get_db)):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    category.name = data["name"]
    category.description = data["description"]

    db.commit()
    db.refresh(category)

    return {
        "message": "Category updated successfully",
        "data": category
    }


# DELETE - Delete Category
@router.delete("/categories/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):

    category = db.query(Category).filter(
        Category.id == category_id
    ).first()

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    db.delete(category)
    db.commit()

    return {
        "message": "Category deleted successfully"
    }