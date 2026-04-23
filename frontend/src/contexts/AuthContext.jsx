import { createContext, useContext, useEffect, useMemo, useState } from 'react';
import { api, setAuthHeader } from '../api/axios';

const AuthContext = createContext(null);

function getStoredToken() {
  return localStorage.getItem('access_token');
}

export function AuthProvider({ children }) {
  const [token, setToken] = useState(getStoredToken());
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const savedToken = getStoredToken();
    if (savedToken) {
      console.log('✓ Token encontrado en localStorage');
      setAuthHeader(savedToken);
      setToken(savedToken);
    } else {
      console.log('✗ No hay token en localStorage');
    }
    setLoading(false);
  }, []);

  const login = async (email, password) => {
    console.log('Intentando login con:', email);
    const response = await api.post('/admin/login/', { email, password });
    const accessToken = response.data.access;
    console.log('✓ Login exitoso, token:', accessToken.substring(0, 20) + '...');
    localStorage.setItem('access_token', accessToken);
    setAuthHeader(accessToken);
    setToken(accessToken);
    return response;
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    setAuthHeader(null);
    setToken(null);
  };

  const value = useMemo(
    () => ({ token, login, logout, loading }),
    [token, loading]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}
