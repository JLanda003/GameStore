# Frontend - GameStore

## Descripción

Esta es la aplicación de frontend construida con Vite + React. Está diseñada para consumir las APIs del backend Django a través de Axios y presentar una interfaz sencilla de administración y consulta.

## Tecnologías

- React 18
- Vite
- Material UI (MUI)
- React Router v6
- Axios

## Carpetas importantes

- `src/`
  - `api/axios.js`: configuración de Axios y baseURL de la API.
  - `contexts/AuthContext.jsx`: gestión de autenticación con token JWT.
  - `components/AppShell.jsx`: barra de navegación y layout principal.
  - `pages/`: páginas principales de la app.

## Rutas principales

- `/login`: inicio de sesión.
- `/`: dashboard principal.
- `/products`: consulta de productos.
- `/clients`: consulta de clientes.
- `/stocks`: consulta de stock.

## Variables de entorno

- `.env.production` contiene:
  - `VITE_API_URL=/api`

- `.frontend.env` contiene:
  - `VITE_API_URL=http://localhost:8000/api`

## Cómo ejecutar localmente

1. Instalar dependencias:

```bash
cd frontend
npm install
```

2. Ejecutar el frontend en modo desarrollo:

```bash
npm run dev
```

3. Abrir el navegador en `http://localhost:4173`.

## Cómo funciona la conexión con el backend

- El frontend usa `axios` para llamar a la API en `VITE_API_URL`.
- Los endpoints protegidos requieren el encabezado `Authorization: Bearer <token>`.
- El token se obtiene al autenticarse en `/admin/login/`.

## Nota

En producción, el build estático se construye y Nginx sirve los archivos generados por Vite.
