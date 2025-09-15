# Reto FastAPI - Gestión de Productos

Proyecto desarrollado con **FastAPI** y **SQLAlchemy**, con base de datos **MySQL** y migraciones gestionadas con **Alembic**.  
Permite crear, actualizar, listar y desactivar productos.

---

## 🚀 Requisitos previos

Antes de comenzar, asegúrate de tener instalado:

- [Python 3.11+](https://www.python.org/downloads/)
- [MySQL 8+](https://dev.mysql.com/downloads/)
- [Git](https://git-scm.com/)

---

## ⚙️ Instalación y configuración

1. **Clonar el repositorio**:

   ```bash
   git clone https://github.com/tu-usuario/reto-fastapi.git
   cd reto-fastapi

2. **Crear y activar entorno virtual**:

    ```bash
    python -m venv venv
    venv\Scripts\activate    # En Windows
    source venv/bin/activate # En Linux/Mac

3. **Instalar dependencias**:

    ```bash
    pip install -r requirements.txt

4. **Instalar dependencias**:

    Crea un archivo .env en la raíz del proyecto con tu conexión a MySQL:

    ```env
    DATABASE_URL=mysql+pymysql://usuario:password@localhost:3306/reto_fastapi

## 🗄️ Configuración de la base de datos MySQL

1. **Crear la base de datos**:

   ```sql
   CREATE DATABASE reto_fastapi CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

2. **Ejecutar migraciones con Alembic**:

    ```bash
    alembic upgrade head

Esto creará la tabla productos junto con la tabla de control alembic_version

## ▶️ Ejecución del proyecto

Inicia el servidor con:

El API estará disponible en:
👉 <http://127.0.0.1:8000>

Documentación automática:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

## 📚 Endpoints disponibles

| Método | Endpoint          | Descripción                |
| ------ | ----------------- | -------------------------- |
| GET    | `/productos/`     | Lista todos los productos  |
| GET    | `/productos/{id}` | Obtiene un producto por ID |
| POST   | `/productos/`     | Crea un nuevo producto     |
| PUT    | `/productos/{id}` | Actualiza un producto      |
| DELETE | `/productos/{id}` | Desactiva un producto      |

## 📬 Ejemplos de requests con Postman

1. **Crear producto**:

    POST <http://127.0.0.1:8000/productos/>

    ```json
    {
        "nombre": "Laptop HP",
        "descripcion": "Laptop de 14 pulgadas",
        "precio": 3200.50,
        "stock": 10,
        "categoria": "Computadores"
    }

2. **Listar productos**:

    GET <http://127.0.0.1:8000/productos/>

3. **Obtener un producto por ID**:

   GET <http://127.0.0.1:8000/productos/1>

4. **Actualizar producto**:

   PUT <http://127.0.0.1:8000/productos/1>

   ```json
    {
        "nombre": "Laptop HP",
        "descripcion": "Laptop de 14 pulgadas",
        "precio": 3200.50,
        "stock": 10,
        "categoria": "Computadores",
        "activo": true
    }
   
5. **Desactivar producto**:

   DELETE <http://127.0.0.1:8000/productos/1>

## ✅ Validaciones implementadas

- **Nombre**
  
  - Obligatorio
  - Longitud entre 1 y 100 caracteres
  - No puede comenzar con espacio en blanco
  - Puede contener letras y números (y espacios interiores)

- **Precio**

  - Obligatorio en creacion
  - Mayor a 0
  - Hasta 10 dígitos con 2 decimales

- **Stock**

  - Obligatorio en creación
  - No puede ser negativo

- **Categoría y Descripción**
  - Opcionales

- **Activo**
  
  - Booleano (true/false)
  - Por defecto true
  
  ## 📌 Notas

  - Si ingresas letras en campos numéricos (precio, stock, id), FastAPI devolverá un **422 Unprocessable Entity** con detalles del error.
  - Todos los errores de validación pueden ser manejados por el **handler global** en main.py para devolver mensajes en español.
  - La API está lista para integrarse con **Postman** o cualquier cliente HTTP.

  ## 🧪 Pruebas Postman

  1.**Crear producto**:

    ![Diapositiva1](./imagenes/Diapositiva1.png)
    ![Diapositiva2](./imagenes/Diapositiva2.png)
    ![Diapositiva3](./imagenes/Diapositiva3.png)
    ![Diapositiva4](./imagenes/Diapositiva4.png)
    ![Diapositiva5](./imagenes/Diapositiva5.png)
    ![Diapositiva6](./imagenes/Diapositiva6.png)
    ![Diapositiva7](./imagenes/Diapositiva7.png)
    ![Diapositiva8](./imagenes/Diapositiva8.png)
    ![Diapositiva9](./imagenes/Diapositiva9.png)

  2.**Lista Productos**:

    ![Diapositiva10](./imagenes/Diapositiva10.png)
    ![Diapositiva11](./imagenes/Diapositiva11.png)
    ![Diapositiva12](./imagenes/Diapositiva12.png)
    ![Diapositiva20](./imagenes/Diapositiva20.png)

  3.**Buscar producto por id**:

    ![Diapositiva13](./imagenes/Diapositiva13.png)
    ![Diapositiva21](./imagenes/Diapositiva21.png)

  4.**Actualizar producto**:

    ![Diapositiva14](./imagenes/Diapositiva14.png)
    ![Diapositiva15](./imagenes/Diapositiva15.png)
    ![Diapositiva16](./imagenes/Diapositiva16.png)
    ![Diapositiva17](./imagenes/Diapositiva17.png)

  5.**Desactivar producto**:

    ![Diapositiva18](./imagenes/Diapositiva18.png)
    ![Diapositiva19](./imagenes/Diapositiva19.png)

## 📂 Estructura del Proyecto

  ```bash
  .
  ├── app
  │   ├── __init__.py
  │   ├── main.py                # Punto de entrada de la aplicación FastAPI
  │   ├── models                  # Modelos SQLAlchemy
  │   │   └── product.py
  │   ├── schemas                 # Esquemas Pydantic
  │   │   └── product.py
  │   ├── crud                    # Funciones CRUD
  │   │   └── product.py
  │   ├── database.py             # Configuración de la base de datos
  │   └── utils                   # Utilidades (validaciones, helpers, etc.)
  │
  ├── imagenes                    # Carpeta con imágenes usadas en README
  │   ├── Diapositiva1.png
  │   ├── Diapositiva2.png
  │   └── ...
  │
  ├── .env                        # Variables de entorno (configuración DB, etc.)
  ├── requirements.txt            # Dependencias del proyecto
  ├── README.md                   # Documentación del proyecto
  └── alembic                     # Migraciones de base de datos
      ├── versions
      └── env.py
