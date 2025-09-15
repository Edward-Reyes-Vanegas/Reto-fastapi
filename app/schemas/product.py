# app/schemas/product.py
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from decimal import Decimal
from datetime import datetime
import re


# Schema compartido para lectura (respuesta)
class ProductRead(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    precio: Decimal
    stock: int
    categoria: Optional[str]
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: datetime
    model_config = {"from_attributes": True}


# Schema para creación
class ProductCreate(BaseModel):
    nombre: str = Field(..., pattern=r'^[A-Za-z0-9\s]+$', min_length=1, max_length=100)   # obligatorio
    descripcion: Optional[str] = None
    precio: Decimal = Field(..., max_digits=10, decimal_places=2)
    stock: int = Field(...)
    categoria: Optional[str] = None
    
    @field_validator("nombre")
    def validar_nombre(cls, v):
        if not v.strip():
            raise ValueError("El nombre no puede estar vacío o solo con espacios")
        if v[0] == " ":
            raise ValueError("El nombre no puede comenzar con un espacio")
        return v

    @field_validator("precio")
    def validar_precio(cls, v):
        if v <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        return v

    @field_validator("stock")
    def validar_stock(cls, v):
        if v < 0:
            raise ValueError("El stock no puede ser negativo")
        return v


# Schema para actualización (todos opcionales)
class ProductUpdate(BaseModel):
    nombre: Optional[str] = Field(None, pattern=r'^[A-Za-z0-9\s]+$', min_length=1, max_length=100)
    descripcion: Optional[str] = None
    precio: Optional[Decimal] = Field(None, max_digits=10, decimal_places=2)
    stock: Optional[int] = Field(None)
    categoria: Optional[str] = None
    activo: Optional[bool] = None
    
    @field_validator("nombre")
    def validar_nombre(cls, v):
        if not v.strip():
            raise ValueError("El nombre no puede estar vacío o solo con espacios")
        if v[0] == " ":
            raise ValueError("El nombre no puede comenzar con un espacio")
        return v

    @field_validator("precio")
    def validar_precio(cls, v):
        if v is not None and v <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        return v

    @field_validator("stock")
    def validar_stock(cls, v):
        if v is not None and v < 0:
            raise ValueError("El stock no puede ser negativo")
        return v

