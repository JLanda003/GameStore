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

const SHIP_FIELDS = [
  { name: 'order', label: 'ID Orden', type: 'number' },
  { name: 'sent_date', label: 'Fecha de Envío', type: 'date' },
  { name: 'delivery_date', label: 'Fecha de Entrega', type: 'date' },
  { name: 'status', label: 'Estado', type: 'text' },
];

export default function ShipsPage() {
  const [ships, setShips] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingShip, setEditingShip] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadShips();
  }, []);

  const loadShips = async () => {
    try {
      console.log('Cargando envíos...');
      setLoading(true);
      const response = await api.get('/gestor/send/');
      console.log('Envíos cargados:', response.data);
      setShips(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar los envíos.';
      console.error('Error al cargar envíos:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingShip(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (ship) => {
    setEditingShip(ship);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingShip(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      if (editingShip) {
        console.log('Actualizando envío:', editingShip.id, formData);
        await api.patch(`/gestor/send/${editingShip.id}/`, formData);
        console.log('Envío actualizado');
      } else {
        console.log('Creando envío:', formData);
        await api.post('/gestor/send/', formData);
        console.log('Envío creado');
      }
      
      await loadShips();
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
    if (window.confirm('¿Estás seguro de que deseas eliminar este envío?')) {
      try {
        console.log('Eliminando envío:', id);
        await api.delete(`/gestor/send/${id}/`);
        console.log('Envío eliminado');
        await loadShips();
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
        <Typography variant="h4">Envíos</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadShips}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Envío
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
              <TableCell>Fecha de Envío</TableCell>
              <TableCell>Fecha de Entrega</TableCell>
              <TableCell>Estado</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {ships.length === 0 ? (
              <TableRow>
                <TableCell colSpan={6} align="center">
                  No hay envíos registrados.
                </TableCell>
              </TableRow>
            ) : (
              ships.map((ship) => (
                <TableRow key={ship.id}>
                  <TableCell>{ship.id}</TableCell>
                  <TableCell>{ship.order}</TableCell>
                  <TableCell>{ship.sent_date}</TableCell>
                  <TableCell>{ship.delivery_date}</TableCell>
                  <TableCell>{ship.status}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(ship)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(ship.id)} color="error">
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
        title={editingShip ? 'Editar Envío' : 'Crear Envío'}
        fields={SHIP_FIELDS}
        initialValues={
          editingShip
            ? {
                order: editingShip.order || '',
                sent_date: editingShip.sent_date || '',
                delivery_date: editingShip.delivery_date || '',
                status: editingShip.status || '',
              }
            : { order: '', sent_date: '', delivery_date: '', status: '' }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
