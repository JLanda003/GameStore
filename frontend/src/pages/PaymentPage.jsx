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

const PAYMENT_FIELDS = [
  { name: 'order', label: 'ID Orden', type: 'number' },
  { name: 'amount', label: 'Monto', type: 'number', step: '0.01' },
  { name: 'method', label: 'Método de Pago', type: 'text' },
  { name: 'status', label: 'Estado', type: 'text' },
];

export default function PaymentPage() {
  const [payments, setPayments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingPayment, setEditingPayment] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadPayments();
  }, []);

  const loadPayments = async () => {
    try {
      console.log('Cargando pagos...');
      setLoading(true);
      const response = await api.get('/gestor/payment/');
      console.log('Pagos cargados:', response.data);
      setPayments(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar los pagos.';
      console.error('Error al cargar pagos:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingPayment(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (payment) => {
    setEditingPayment(payment);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingPayment(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      const cleanData = {
        order: formData.order,
        amount: parseFloat(formData.amount),
        method: formData.method,
        status: formData.status,
      };
      
      if (editingPayment) {
        console.log('Actualizando pago:', editingPayment.id, cleanData);
        await api.patch(`/gestor/payment/${editingPayment.id}/`, cleanData);
        console.log('Pago actualizado');
      } else {
        console.log('Creando pago:', cleanData);
        await api.post('/gestor/payment/', cleanData);
        console.log('Pago creado');
      }
      
      await loadPayments();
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
    if (window.confirm('¿Estás seguro de que deseas eliminar este pago?')) {
      try {
        console.log('Eliminando pago:', id);
        await api.delete(`/gestor/payment/${id}/`);
        console.log('Pago eliminado');
        await loadPayments();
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
        <Typography variant="h4">Pagos</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadPayments}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Pago
          </Button>
        </Stack>
      </Stack>

      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Orden</TableCell>
              <TableCell>Monto</TableCell>
              <TableCell>Método</TableCell>
              <TableCell>Estado</TableCell>
              <TableCell>Fecha</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {payments.length === 0 ? (
              <TableRow>
                <TableCell colSpan={7} align="center">
                  No hay pagos registrados.
                </TableCell>
              </TableRow>
            ) : (
              payments.map((payment) => (
                <TableRow key={payment.id}>
                  <TableCell>{payment.id}</TableCell>
                  <TableCell>{payment.order}</TableCell>
                  <TableCell>${payment.amount}</TableCell>
                  <TableCell>{payment.method}</TableCell>
                  <TableCell>{payment.status}</TableCell>
                  <TableCell>{payment.date}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(payment)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(payment.id)} color="error">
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
        title={editingPayment ? 'Editar Pago' : 'Crear Pago'}
        fields={PAYMENT_FIELDS}
        initialValues={
          editingPayment
            ? {
                order: editingPayment.order || '',
                amount: editingPayment.amount || '',
                method: editingPayment.method || '',
                status: editingPayment.status || '',
              }
            : { order: '', amount: '', method: '', status: '' }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
