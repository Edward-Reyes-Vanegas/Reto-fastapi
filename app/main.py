# app/main.py
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError
import logging
import traceback

# importa tu router normalmente
from .routes import products  # asume que existe app/routes/products.py

# logger - usa el logger de uvicorn si existe
logger = logging.getLogger("uvicorn.error")
if not logger.handlers:
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

app = FastAPI(title="API Productos", version="1.0")

app.include_router(products.router)


# -> Helper: normalizar la ubicación del error a 'body.precio' o 'path.product_id'
def _loc_to_str(loc) -> str:
    # loc viene como tupla/lista, ej. ("body", "precio")
    try:
        return ".".join(str(p) for p in loc)
    except Exception:
        return str(loc)


# ---------------------------
# Handler para validaciones Pydantic / FastAPI (RequestValidationError)
# ---------------------------
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Intercepta los errores de validación (Pydantic).
    Traduce tipos comunes a mensajes en español y devuelve JSON consistente.
    """
    errores = []
    for err in exc.errors():
        loc = _loc_to_str(err.get("loc", []))
        tipo = err.get("type", "")
        msg = err.get("msg", "")

        # Mapeo de tipos frecuentes a mensajes amigables
        if tipo == "int_parsing" or tipo.startswith("int"):
            user_msg = "El campo debe ser un número entero"
        elif tipo == "decimal_parsing":
            user_msg = "El campo debe ser un número decimal"
        elif tipo == "greater_than":
            # validación built-in gt en Field(...)
            user_msg = "El valor debe ser mayor que 0"
        elif tipo == "string_too_short" or "too_short" in tipo:
            user_msg = "El texto es demasiado corto"
        elif tipo == "missing" or tipo.endswith("required"):
            user_msg = "Este campo es obligatorio"
        elif tipo.startswith("value_error"):
            # los validators personalizados suelen producir "value_error" con msg personalizado
            user_msg = msg
        else:
            user_msg = msg  # fallback al mensaje original

        errores.append({"campo": loc, "mensaje": user_msg})

    logger.debug("RequestValidationError: %s", exc.errors())
    return JSONResponse(status_code=400, content={"detail": errores})


# ---------------------------
# Handler para HTTPException (las que lanzas manualmente)
# ---------------------------
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """
    Mantiene el formato uniforme para las excepciones HTTP que lanzas con raise HTTPException(...)
    """
    # exc.detail puede ser str, dict, list — estandarizamos
    detail = exc.detail if isinstance(exc.detail, (dict, list, str)) else str(exc.detail)
    return JSONResponse(status_code=exc.status_code, content={"detail": detail})


# ---------------------------
# Handler para IntegrityError (errores de BD no manejados)
# ---------------------------
@app.exception_handler(IntegrityError)
async def sqlalchemy_integrity_error_handler(request: Request, exc: IntegrityError):
    """
    Captura errores de integridad de SQLAlchemy (ej. unique constraint) que no lleguen a ser capturados.
    Devuelve mensaje controlado y hace logging del error real.
    """
    logger.exception("IntegrityError en DB: %s", exc)
    # intentamos detectar duplicados por texto (varía según el motor)
    raw = str(exc.orig) if hasattr(exc, "orig") else str(exc)
    if "Duplicate" in raw or "duplicate" in raw.lower() or "unique" in raw.lower():
        return JSONResponse(
            status_code=400,
            content={"detail": [{"mensaje": "Registro duplicado en la base de datos", "error": raw}]},
        )
    return JSONResponse(
        status_code=400,
        content={"detail": [{"mensaje": "Error de integridad en la base de datos", "error": raw}]},
    )


# ---------------------------
# Handler global para excepciones no controladas
# ---------------------------
@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """
    Atrapa cualquier excepción no prevista, registra detalles y devuelve un mensaje genérico (500).
    """
    logger.exception("Unhandled exception: %s", exc)
    # no se devuelve el traceback al usuario por seguridad
    return JSONResponse(
        status_code=500,
        content={"detail": [{"mensaje": "Error interno del servidor"}]},
    )
