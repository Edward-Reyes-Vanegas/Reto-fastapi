# app/routes/products.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import crud, models
from ..schemas.product import ProductCreate, ProductRead, ProductUpdate
from ..database import SessionLocal
from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/productos", tags=["productos"])

# Dependencia DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[ProductRead])
def list_products(db: Session = Depends(get_db)):
    return crud.get_active_products(db)

@router.get("/{product_id}", response_model=ProductRead)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product or not product.activo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    return product

@router.post("/", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    try:
        product = crud.create_product(db, product_in)
        return product
    except IntegrityError as e:
        # nombre duplicado -> 400 Bad Request
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El nombre del producto ya existe")

@router.put("/{product_id}", response_model=ProductRead)
def update_product(product_id: int, product_in: ProductUpdate, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    try:
        product = crud.update_product(db, product, product_in)
        return product
    except IntegrityError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Nombre de producto duplicado")

@router.delete("/{product_id}", response_model=ProductRead)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Producto no encontrado")
    product = crud.deactivate_product(db, product)
    return product
