# Sistema de Picking Inteligente para Almacenes

Proyecto 6 - Taller de Lenguajes de Programación.

## Integrantes

- Brando Ortiz
- Mislena Puicón
- Gabriel Rojas
- Felipe Córdova
- Alonso

## Tecnologías

- Python
- Django
- Django REST Framework
- SQLite
- Bootstrap 5
- Alpine.js
- JWT
- Swagger

## Instalación

Crear el entorno virtual:

```powershell
python -m venv .venv
```

Activar el entorno virtual:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

Aplicar las migraciones:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Ejecutar el servidor de desarrollo:

```powershell
python manage.py runserver
```

## Direcciones

- Sistema web: http://localhost:8000/
- Administración: http://localhost:8000/admin/
- Swagger: http://localhost:8000/api/docs/

## Pruebas

```powershell
python manage.py test
coverage run --source=usuarios,almacen,pedidos,picking,reportes manage.py test
coverage report -m
```

## Distribución de módulos

| Integrante | Aplicación |
|---|---|
| Brando Ortiz | usuarios, configuración y autenticación |
| Mislena Puicón | almacen |
| Gabriel Rojas | pedidos |
| Felipe Córdova | picking |
| Alonso | reportes |

## Estado del proyecto

La configuración inicial, autenticación, roles, permisos,
plantilla web base y pruebas de usuarios están implementados.

Los demás módulos se encuentran en desarrollo.