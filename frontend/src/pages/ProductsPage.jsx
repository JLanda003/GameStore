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

const PRODUCT_FIELDS = [
  { name: 'key', label: 'Clave', type: 'text' },
  { name: 'name', label: 'Nombre', type: 'text' },
  { name: 'description', label: 'Descripción', type: 'text', multiline: true, rows: 2 },
  { name: 'price', label: 'Precio', type: 'number' },
];

export default function ProductsPage() {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingProduct, setEditingProduct] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadProducts();
  }, []);

  const loadProducts = async () => {
    try {
      console.log('Cargando productos...');
      setLoading(true);
      const response = await api.get('/warehouse/product/');
      console.log('Productos cargados:', response.data);
      setProducts(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar los productos.';
      console.error('Error al cargar productos:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingProduct(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (product) => {
    setEditingProduct(product);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingProduct(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      if (editingProduct) {
        console.log('Actualizando producto:', editingProduct.id, formData);
        await api.patch(`/warehouse/product/${editingProduct.id}/`, formData);
        console.log('Producto actualizado');
      } else {
        console.log('Creando producto:', formData);
        await api.post('/warehouse/product/', formData);
        console.log('Producto creado');
      }
      
      await loadProducts();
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
    if (window.confirm('¿Estás seguro de que deseas eliminar este producto?')) {
      try {
        console.log('Eliminando producto:', id);
        await api.delete(`/warehouse/product/${id}/`);
        console.log('Producto eliminado');
        await loadProducts();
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
        <Typography variant="h4">Productos</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadProducts}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Producto
          </Button>
        </Stack>
      </Stack>

      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>Clave</TableCell>
              <TableCell>Nombre</TableCell>
              <TableCell>Precio</TableCell>
              <TableCell>Descripción</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {products.length === 0 ? (
              <TableRow>
                <TableCell colSpan={5} align="center">
                  No hay productos registrados.
                </TableCell>
              </TableRow>
            ) : (
              products.map((product) => (
                <TableRow key={product.id || product.key}>
                  <TableCell>{product.key}</TableCell>
                  <TableCell>{product.name}</TableCell>
                  <TableCell>{product.price}</TableCell>
                  <TableCell>{product.description}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(product)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(product.id)} color="error">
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
        title={editingProduct ? 'Editar Producto' : 'Crear Producto'}
        fields={PRODUCT_FIELDS}
        initialValues={
          editingProduct
            ? {
                key: editingProduct.key || '',
                name: editingProduct.name || '',
                description: editingProduct.description || '',
                price: editingProduct.price || '',
              }
            : { key: '', name: '', description: '', price: '' }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
