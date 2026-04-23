# GameStore

Proyecto base con backend Django, frontend React/Vite y Docker.

## Contenido

- `backend/` - API en Django y Django REST Framework.
- `frontend/` - Aplicación React/Vite con Material UI.
- `docker/` - Dockerfiles para backend, frontend y Nginx.
- `docker-compose.yml` - Orquesta los servicios de base de datos, backend y nginx.

## Arquitectura

- `db`: contenedor PostgreSQL.
- `backend`: servicio Django que expone la API en `http://localhost:8000/api/v1`.
- `nginx`: sirve el frontend estático construido y hace proxy de `/api/` al backend.

## Ejecución

```bash
docker compose up --build
```

Después de levantarse los servicios:

- Frontend en: `http://localhost`
- Backend en: `http://localhost:8000`

## Documentación adicional

- `frontend/README.md` - información de configuración y ejecución del frontend.
- `backend/README.md` - documentación de endpoints y autenticación.

## Variables de entorno

- `.frontend.env` - configuración de la URL de la API para desarrollo.
- `frontend/.env.production` - configuración de la URL de la API para producción.
- `.backend.env` - variables de entorno de Django.
- `.db.env` - configuración de la base de datos PostgreSQL.
# GameStore MultiProfile
