# Tienda Online (Flask + PostgreSQL)

Proyecto final del tutorial paso a paso de la materia POO Python (RDA3). Implementa una tienda online completa con catálogo, carrito de compras, sistema de autenticación, roles y carga de imágenes.

## Características implementadas

*   **Semana 1:** Configuración inicial, base de datos PostgreSQL, ORM con herencia polimórfica.
*   **Semana 2:** Sistema CRUD para productos, registro de usuarios, login con contraseñas encriptadas.
*   **Semana 3:** Roles (Admin/Cliente), protección de rutas mediante decoradores, carrito de compras.
*   **Mejoras adicionales:** Subida de imágenes para productos y diseño avanzado responsivo usando Bootstrap.

## Requisitos previos

*   Python 3.10 o superior
*   PostgreSQL instalado y corriendo localmente

## Instalación y ejecución

1.  **Clonar el repositorio:** (si aplica)
    ```bash
    git clone <url-del-repositorio>
    cd tienda_online
    ```

2.  **Crear y activar el entorno virtual:**
    ```bash
    python -m venv venv
    
    # En Windows (CMD):
    venv\Scripts\activate
    # En Windows (PowerShell):
    venv\Scripts\Activate.ps1
    # En macOS/Linux:
    source venv/bin/activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install Flask Flask-SQLAlchemy psycopg2-binary python-dotenv Werkzeug
    ```

4.  **Configurar base de datos:**
    Asegúrate de crear una base de datos en PostgreSQL llamada `tienda_online` y de que el archivo `.env` exista con tus credenciales.

5.  **Inicializar la base de datos (crear tablas y usuarios por defecto):**
    ```bash
    python init_db.py
    ```

6.  **Ejecutar la aplicación:**
    ```bash
    python app.py
    ```

La aplicación estará disponible en `http://127.0.0.1:5000/`.

## Credenciales de prueba

El script `init_db.py` crea dos cuentas predeterminadas:

*   **Administrador:**
    *   Correo: `admin@tienda.com`
    *   Contraseña: `admin123`
*   **Cliente:**
    *   Correo: `cliente@tienda.com`
    *   Contraseña: `cliente123`

## Capturas de Pantalla

### 1. Catálogo de Productos
![alt text](catalogo.png)

### 2. Detalle de Producto
![alt text](detalle_producto.png)

### 3. Carrito de Compras
![alt text](carrito_compras.png)
