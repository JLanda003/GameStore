import AppBar from '@mui/material/AppBar';
import Box from '@mui/material/Box';
import Button from '@mui/material/Button';
import IconButton from '@mui/material/IconButton';
import Toolbar from '@mui/material/Toolbar';
import Typography from '@mui/material/Typography';
import { Link as RouterLink, useLocation } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';

const navItems = [
  { label: 'Inicio', path: '/' },
  { label: 'Productos', path: '/products' },
  { label: 'Clientes', path: '/clients' },
  { label: 'Stocks', path: '/stocks' },
  { label: 'Órdenes', path: '/orders' },
  { label: 'Empleados', path: '/employees' },
  { label: 'Pagos', path: '/payments' },
  { label: 'Envíos', path: '/ships' },
];

export function AppShell() {
  const { token, logout } = useAuth();
  const { pathname } = useLocation();

  return (
    <Box sx={{ flexGrow: 1 }}>
      <AppBar position="fixed">
        <Toolbar>
          <IconButton edge="start" color="inherit" aria-label="logo" sx={{ mr: 2 }} component={RouterLink} to="/tetris">
            🎮
          </IconButton>
          <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
            GameStore
          </Typography>
          {token && (
            <Box sx={{ display: { xs: 'none', md: 'flex' }, gap: 1, mr: 2 }}>
              {navItems.map((item) => (
                <Button
                  key={item.path}
                  color="inherit"
                  component={RouterLink}
                  to={item.path}
                  disabled={pathname === item.path}
                >
                  {item.label}
                </Button>
              ))}
            </Box>
          )}
          {token ? (
            <Button color="inherit" onClick={logout} component={RouterLink} to="/login">
              Cerrar sesión
            </Button>
          ) : (
            <Button color="inherit" component={RouterLink} to="/login">
              Iniciar sesión
            </Button>
          )}
        </Toolbar>
      </AppBar>
    </Box>
  );
}
