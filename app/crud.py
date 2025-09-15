# app/crud.py
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Product
from .schemas.product import ProductCreate, ProductUpdate
from sqlalchemy.exc import IntegrityError

def get_product(db: Session, product_id: int):
    return db.get(Product, product_id)

def get_active_products(db: Session):
    stmt = select(Product).where(Product.activo == True)
    return db.scalars(stmt).all()

def create_product(db: Session, product_in: ProductCreate):
    product = Product(
        nombre=product_in.nombre,
        descripcion=product_in.descripcion,
        precio=product_in.precio,
        stock=product_in.stock,
        categoria=product_in.categoria,
        activo=True,
    )
    db.add(product)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(product)
    return product

def update_product(db: Session, db_product: Product, product_in: ProductUpdate):
    for field, value in product_in.model_dump(exclude_unset=True).items():
        setattr(db_product, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise
    db.refresh(db_product)
    return db_product

def deactivate_product(db: Session, db_product: Product):
    db_product.activo = False
    db.commit()
    db.refresh(db_product)
    return db_product
