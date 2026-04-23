import axios from 'axios';

const apiUrl = import.meta.env.VITE_API_URL ?? 'http://localhost:8000/api';
const baseURL = `${apiUrl.replace(/\/$/, '')}/v1`;

console.log('API Base URL:', baseURL);

export const api = axios.create({
  baseURL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export function setAuthHeader(token) {
  if (token) {
    api.defaults.headers.common.Authorization = `Bearer ${token}`;
    console.log('✓ Token de autorización configurado');
  } else {
    delete api.defaults.headers.common.Authorization;
    console.log('✗ Token de autorización removido');
  }
}

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token && !config.headers['Authorization']) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  console.log('→ Request:', config.method?.toUpperCase(), config.url, config.headers.Authorization ? '(with token)' : '(no token)');
  return config;
});

api.interceptors.response.use(
  (response) => {
    console.log('← Response OK:', response.status, response.config.url);
    return response;
  },
  (error) => {
    console.error('← Response ERROR:', error.response?.status, error.response?.data || error.message);
    return Promise.reject(error);
  }
);

