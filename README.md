# **DevBlog — Plataforma de Publicaciones en Django**

Aplicación web full-stack tipo blog desarrollada con **Python** y **Django**. Permite a los usuarios registrarse, gestionar su perfil público y crear, editar, buscar y eliminar publicaciones con imágenes destacadas y URLs amigables mediante slugs automáticos.

# **Tecnologías utilizadas**

* **Backend:** Python 3, Django 6  
* **Base de datos:** SQLite (`db.sqlite3`)  
* **Frontend:** HTML5, CSS3 personalizado, Bootstrap 5.3, Bootstrap Icons, JavaScript (Vanilla)  
* **Gestión de imágenes y configuración:** Pillow, python-decouple

# **Funcionalidades principales**

## **Gestión de Publicaciones (`posts`)**

* **CRUD completo:** Creación, lectura, edición y eliminación de posts con carga opcional de imagen destacada.  
* **Control de estado:** Filtrado de publicaciones por estado (`borrador` / `publicado`) y ordenamiento cronológico.  
* **URLs amigables:** Generación automática de `slug` único a partir del título de cada post.  
* **Buscador integrado:** Filtrado dinámico por palabras clave en títulos y contenidos mediante consultas `Q`.  
* **Seguridad y validaciones:** Validación de longitud mínima en campos (`MinLengthValidator`) y control de autoría para que solo el creador de un post pueda editarlo o eliminarlo.

## **Cuentas y Perfiles (`accounts`)**

* **Autenticación completa:** Registro de usuarios con formulario extendido (`UserCreationForm`), inicio de sesión, cierre de sesión seguro por `POST` y cambio de contraseña con redirección automática.  
* **Perfiles de usuario:** Modelo `Perfil` asociado mediante relación `OneToOneField` al usuario, con avatar, biografía y enlace web personal.  
* **Panel administrativo (`/admin/`):** Configuración personalizada de modelos para administrar usuarios, perfiles y publicaciones.

# **Estructura del proyecto**

mi_blog/
├── accounts/           # App de autenticación, registro y perfiles de usuario
├── blog_project/       # Configuración principal del proyecto (settings, urls, wsgi/asgi)
├── posts/              # App de gestión de publicaciones, buscador y slugs
├── static/             # Archivos estáticos globales (CSS personalizado y scripts JS)
├── templates/          # Plantilla base (base.html) con navegación y mensajes flash
├── manage.py
└── requirements.txt

# **Instalación y ejecución desde cero**

Este repositorio no incluye la base de datos local (`db.sqlite3`) ni la carpeta de archivos subidos (`media/`). Sigue estos pasos para reconstruir y probar el proyecto localmente desde cero:

## **1. Clonar el repositorio**

git clone https\://github.com/tu-usuario/mi_blog.git  
cd mi_blog

## **2. Crear y activar el entorno virtual**

En **Windows (PowerShell / CMD)**:

python -m venv .venv
.venv\Scripts\activate

En **Linux / macOS**:

python3 -m venv .venv
source .venv/bin/activate

## **3. Instalar dependencias**

pip install -r requirements.txt

## **4. Configurar variables de entorno**

Crea un archivo `.env` en la raíz del proyecto (al mismo nivel que `manage.py`) con tus variables de entorno locales de desarrollo:v  
SECRET_KEY=clave_secreta_de_desarrollo_local  
DEBUG=True

## **5. Ejecutar migraciones para construir la base de datos**

Este comando creará el archivo `db.sqlite3` local con todas las tablas necesarias:

python manage.py migrate


## **6. Crear un superusuario (para probar el panel `/admin/`)**

python manage.py createsuperuser

*(Sigue las instrucciones en pantalla para definir nombre de usuario, correo y contraseña).*

## **7. Iniciar el servidor de desarrollo**

python manage.py runserver

Abre tu navegador en `http://127.0.0.1:8000/` para usar la aplicación, o ingresa a `http://127.0.0.1:8000/admin/` con tu superusuario.Nota sobre archivos multimedia (media/): La carpeta media/ se generará automáticamente en la raíz del proyecto la primera vez que subas una imagen en un post o un avatar en un perfil. Asegúrate de que los posts que crees tengan estado Publicado (puedes cambiarlo desde `/admin/` si por defecto se guardan como borrador) para visualizarlos en la página principal.

# **Autor**

Agustín Leonel Coria  
Técnico Desarrollador de Software \| Full-Stack Developer

* LinkedIn: [linkedin.com/in/agustin-coria-576848238](https://www.linkedin.com/in/agustin-coria-576848238/)

