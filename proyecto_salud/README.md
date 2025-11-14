- Requisitos del sistema | Software necesario:

       Python 3.10 o superior

       Pip (administrador de paquetes)

       MySQL Server (versión recomendada: 8.x)

       MySQL Workbench (opcional)

       Git (opcional, si se usa repositorio)

       Entorno virtual (recomendado): venv

- Crear proyecto:
      
       django-admin startproject proyecto_salud

- Crear el entorno virtual y activalo:

       python -m venv venv
       venv\Scripts\activate
 
- Crea la app

       python manage.py startapp catalog
       En el archivo settings.py escribir 'catalog',

- Configurar la conexión a MYSQL:

       pip install mysqlclient
       python.exe -m pip install --upgrade pip

- En settings cambiar el anterior DATABASES por el siguiente:

       DATABASES = {
           'default': {
               'ENGINE': 'django.db.backends.mysql',
               'NAME': 'proyecto_salud',
               'USER': 'root',
               'PASSWORD': 'admin123',
               'HOST': 'localhost',
               'PORT':'3306',
           }
       }

- Super Usuario:
       
       python manage.py createsuperuser

- Migraciones:

       python manage.py makemigrations
       python manage.py migrate


- Ejecuta el servidor:
 
       python manage.py runserver

- Navegación:
       
       http://127.0.0.1:8000/admin/
       http://127.0.0.1:8000/pacientes/
       http://127.0.0.1:8000/contacto_salud/

       