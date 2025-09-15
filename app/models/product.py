# app/models/product.py
from sqlalchemy import Column, Integer, String, Text, Numeric, Boolean, DateTime, func, UniqueConstraint
from ..database import Base

class Product(Base):
    __tablename__ = "productos"
    __table_args__ = (UniqueConstraint("nombre", name="uq_product_nombre"), )

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, unique=True, index=True)
    descripcion = Column(Text, nullable=True)
    precio = Column(Numeric(10, 2), nullable=False)
    stock = Column(Integer, nullable=False, default=0)
    categoria = Column(String(50), nullable=True)
    activo = Column(Boolean, nullable=False, default=True)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    fecha_actualizacion = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
