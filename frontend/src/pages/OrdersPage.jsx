import { useEffect, useState } from 'react';
import { api } from '../api/axios';
import FormDialog from '../components/FormDialog';
import {
  Alert,
  Box,
  Button,
  CircularProgress,
  IconButton,
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
  Stack,
} from '@mui/material';
import EditIcon from '@mui/icons-material/Edit';
import DeleteIcon from '@mui/icons-material/Delete';
import AddIcon from '@mui/icons-material/Add';
import RefreshIcon from '@mui/icons-material/Refresh';

const ORDER_FIELDS = [
  { name: 'client', label: 'ID Cliente', type: 'number' },
  { name: 'user', label: 'ID Usuario', type: 'number' },
  { name: 'status', label: 'Estado', type: 'text' },
];

export default function OrdersPage() {
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingOrder, setEditingOrder] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadOrders();
  }, []);

  const loadOrders = async () => {
    try {
      console.log('Cargando órdenes...');
      setLoading(true);
      const response = await api.get('/gestor/order/');
      console.log('Órdenes cargadas:', response.data);
      setOrders(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar las órdenes.';
      console.error('Error al cargar órdenes:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingOrder(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (order) => {
    setEditingOrder(order);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingOrder(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      if (editingOrder) {
        console.log('Actualizando orden:', editingOrder.id, formData);
        await api.patch(`/gestor/order/${editingOrder.id}/`, formData);
        console.log('Orden actualizada');
      } else {
        console.log('Creando orden:', formData);
        await api.post('/gestor/order/', formData);
        console.log('Orden creada');
      }
      
      await loadOrders();
      handleCloseDialog();
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || 'Error al guardar';
      console.error('Error:', errorMsg);
      setFormError(errorMsg);
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('¿Estás seguro de que deseas eliminar esta orden?')) {
      try {
        console.log('Eliminando orden:', id);
        await api.delete(`/gestor/order/${id}/`);
        console.log('Orden eliminada');
        await loadOrders();
      } catch (err) {
        const errorMsg = err.response?.data?.message || 'Error al eliminar';
        console.error('Error:', errorMsg);
        setError(errorMsg);
      }
    }
  };

  if (loading) {
    return (
      <Box display="flex" justifyContent="center" mt={4}>
        <CircularProgress />
      </Box>
    );
  }

  return (
    <Box>
      <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
        <Typography variant="h4">Órdenes</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadOrders}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Orden
          </Button>
        </Stack>
      </Stack>

      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Cliente</TableCell>
              <TableCell>Usuario</TableCell>
              <TableCell>Estado</TableCell>
              <TableCell>Creada</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {orders.length === 0 ? (
              <TableRow>
                <TableCell colSpan={6} align="center">
                  No hay órdenes registradas.
                </TableCell>
              </TableRow>
            ) : (
              orders.map((order) => (
                <TableRow key={order.id}>
                  <TableCell>{order.id}</TableCell>
                  <TableCell>{order.client_name || order.client?.name || order.client}</TableCell>
                  <TableCell>{order.user_name || order.user?.username || order.user}</TableCell>
                  <TableCell>{order.status || '-'}</TableCell>
                  <TableCell>{order.created}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(order)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(order.id)} color="error">
                      <DeleteIcon />
                    </IconButton>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </TableContainer>

      <FormDialog
        open={dialogOpen}
        onClose={handleCloseDialog}
        title={editingOrder ? 'Editar Orden' : 'Crear Orden'}
        fields={ORDER_FIELDS}
        initialValues={
          editingOrder
            ? {
                client: editingOrder.client || '',
                user: editingOrder.user || '',
                status: editingOrder.status || '',
              }
            : { client: '', user: '', status: '' }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
