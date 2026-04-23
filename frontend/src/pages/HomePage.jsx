import { Grid, Paper, Typography, Button, Box } from '@mui/material';
import { Link as RouterLink } from 'react-router-dom';

const cards = [
  { title: 'Productos', description: 'Consulta, crea y edita los productos disponibles en el sistema.', path: '/products' },
  { title: 'Clientes', description: 'Revisa la lista de clientes registrados, agrega nuevos o edita existentes.', path: '/clients' },
  { title: 'Stocks', description: 'Visualiza los registros de stock, crea nuevos o actualiza existentes.', path: '/stocks' },
  { title: 'Órdenes', description: 'Gestiona las órdenes de compra, crea y actualiza según sea necesario.', path: '/orders' },
  { title: 'Empleados', description: 'Administra la información de los empleados y sus datos laborales.', path: '/employees' },
  { title: 'Pagos', description: 'Registra y gestiona los pagos asociados a las órdenes de compra.', path: '/payments' },
  { title: 'Envíos', description: 'Controla el seguimiento y estado de los envíos de las órdenes.', path: '/ships' },
];

export default function HomePage() {
  return (
    <Box>
      <Typography variant="h4" gutterBottom>
        Bienvenido a GameStore
      </Typography>
      <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
        Utiliza el panel de navegación para consultar los endpoints del backend y ver la información que ya está disponible en la API.
      </Typography>
      <Grid container spacing={2}>
        {cards.map((card) => (
          <Grid item xs={12} md={4} key={card.title}>
            <Paper sx={{ p: 3, minHeight: 190, display: 'flex', flexDirection: 'column', justifyContent: 'space-between' }}>
              <Box>
                <Typography variant="h6" gutterBottom>
                  {card.title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {card.description}
                </Typography>
              </Box>
              <Button component={RouterLink} to={card.path} variant="contained">
                Ver {card.title}
              </Button>
            </Paper>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}
