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

const STOCK_FIELDS = [
  { name: 'product', label: 'ID Producto', type: 'number' },
  { name: 'stored', label: 'Almacenado', type: 'number' },
  { name: 'digital', label: 'ID Digital (opcional)', type: 'number' },
  { name: 'physical', label: 'ID Físico (opcional)', type: 'number' },
];

export default function StocksPage() {
  const [stocks, setStocks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingStock, setEditingStock] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadStocks();
  }, []);

  const loadStocks = async () => {
    try {
      console.log('Cargando stocks...');
      setLoading(true);
      const response = await api.get('/warehouse/stock/');
      console.log('Stocks cargados:', response.data);
      setStocks(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar los stocks.';
      console.error('Error al cargar stocks:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingStock(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (stock) => {
    setEditingStock(stock);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingStock(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      const cleanData = {
        product: formData.product,
        stored: formData.stored,
        digital: formData.digital || null,
        physical: formData.physical || null,
      };
      
      if (editingStock) {
        console.log('Actualizando stock:', editingStock.id, cleanData);
        await api.patch(`/warehouse/stock/${editingStock.id}/`, cleanData);
        console.log('Stock actualizado');
      } else {
        console.log('Creando stock:', cleanData);
        await api.post('/warehouse/stock/', cleanData);
        console.log('Stock creado');
      }
      
      await loadStocks();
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
    if (window.confirm('¿Estás seguro de que deseas eliminar este registro de stock?')) {
      try {
        console.log('Eliminando stock:', id);
        await api.delete(`/warehouse/stock/${id}/`);
        console.log('Stock eliminado');
        await loadStocks();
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
        <Typography variant="h4">Stocks</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadStocks}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Stock
          </Button>
        </Stack>
      </Stack>

      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Producto</TableCell>
              <TableCell>Digital</TableCell>
              <TableCell>Físico</TableCell>
              <TableCell>Almacenado</TableCell>
              <TableCell>Actualizado</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {stocks.length === 0 ? (
              <TableRow>
                <TableCell colSpan={7} align="center">
                  No hay registros de stock.
                </TableCell>
              </TableRow>
            ) : (
              stocks.map((stock) => (
                <TableRow key={stock.id}>
                  <TableCell>{stock.id}</TableCell>
                  <TableCell>{stock.product_name || stock.product?.name || stock.product}</TableCell>
                  <TableCell>{stock.digital || '-'}</TableCell>
                  <TableCell>{stock.physical || '-'}</TableCell>
                  <TableCell>{stock.stored}</TableCell>
                  <TableCell>{stock.updated}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(stock)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(stock.id)} color="error">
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
        title={editingStock ? 'Editar Stock' : 'Crear Stock'}
        fields={STOCK_FIELDS}
        initialValues={
          editingStock
            ? {
                product: editingStock.product || '',
                stored: editingStock.stored || '',
                digital: editingStock.digital || '',
                physical: editingStock.physical || '',
              }
            : { product: '', stored: '', digital: '', physical: '' }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
