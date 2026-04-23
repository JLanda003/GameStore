FROM node:20-alpine AS builder

WORKDIR /app
COPY frontend/package*.json ./
RUN npm install
COPY frontend ./
RUN npm run build

FROM nginx:alpine

# Elimina config default
RUN rm /etc/nginx/conf.d/default.conf

# Copia tu configuración
COPY docker/nginx/default.conf /etc/nginx/conf.d/

# Copia los archivos estáticos del build de Vite
COPY --from=builder /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]