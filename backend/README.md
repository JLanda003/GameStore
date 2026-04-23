# Backend - GameStore

## Descripción

Esta es la API backend construida con Django y Django REST Framework. Proporciona endpoints para administrar clientes, usuarios, empleados, productos, órdenes y stock.

## Tecnologías

- Python 3
- Django 5
- Django REST Framework
- django-cors-headers
- djangorestframework-simplejwt
- PostgreSQL

## Cómo ejecutar

1. Configurar las variables de entorno en `.backend.env`.
2. Iniciar los servicios con Docker Compose:

```bash
docker compose up --build
```

3. El backend quedará disponible en:

- `http://localhost:8000`

## Rutas de API

Las rutas principales están montadas en `/api/v1`.

### Administradores y usuarios

Base: `/api/v1/admin/`

- `POST /api/v1/admin/login/`
  - Autenticación de usuario.
  - Cuerpo: `{ "email": "...", "password": "..." }`
  - Respuesta: `access`, `refresh`, `isAdmin`.

- `GET /api/v1/admin/client/`
  - Lista clientes.
- `GET /api/v1/admin/client/{id}/`
  - Detalle de un cliente.
- `POST /api/v1/admin/client/`
  - Crea un cliente.
- `PATCH /api/v1/admin/client/{id}/`
  - Actualiza cliente.

- `GET /api/v1/admin/user/`
  - Lista usuarios.
- `GET /api/v1/admin/user/{id}/`
  - Detalle de un usuario.
- `POST /api/v1/admin/user/`
  - Crea un usuario.
- `PATCH /api/v1/admin/user/{id}/`
  - Actualiza usuario.

- `GET /api/v1/admin/employee/`
  - Lista empleados.
- `GET /api/v1/admin/employee/{id}/`
  - Detalle de un empleado.
- `POST /api/v1/admin/employee/`
  - Crea un empleado.
- `PATCH /api/v1/admin/employee/{id}/`
  - Actualiza empleado.

### Órdenes y procesos

Base: `/api/v1/gestor/`

- `GET /api/v1/gestor/order/`
- `GET /api/v1/gestor/order/{id}/`
- `POST /api/v1/gestor/order/`
- `PATCH /api/v1/gestor/order/{id}/`

- `GET /api/v1/gestor/order-detail/`
- `GET /api/v1/gestor/order-detail/{id}/`
- `POST /api/v1/gestor/order-detail/`
- `PATCH /api/v1/gestor/order-detail/{id}/`

- `GET /api/v1/gestor/payment/`
- `GET /api/v1/gestor/payment/{id}/`
- `POST /api/v1/gestor/payment/`
- `PATCH /api/v1/gestor/payment/{id}/`

- `GET /api/v1/gestor/send/`
- `GET /api/v1/gestor/send/{id}/`
- `POST /api/v1/gestor/send/`
- `PATCH /api/v1/gestor/send/{id}/`

### Productos y stock

Base: `/api/v1/warehouse/`

- `GET /api/v1/warehouse/product/`
- `GET /api/v1/warehouse/product/{id}/`
- `POST /api/v1/warehouse/product/`
- `PATCH /api/v1/warehouse/product/{id}/`

- `GET /api/v1/warehouse/stock/`
- `GET /api/v1/warehouse/stock/{id}/`
- `POST /api/v1/warehouse/stock/`
- `PATCH /api/v1/warehouse/stock/{id}/`

## Autenticación

- El backend protege los endpoints con JWT.
- Debes enviar el token en el header `Authorization: Bearer <token>`.

## Configuración de CORS

- El backend permite orígenes cruzados para que el frontend pueda consumir la API.
