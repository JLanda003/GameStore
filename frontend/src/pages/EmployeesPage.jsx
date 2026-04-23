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

const EMPLOYEE_FIELDS = [
  { name: 'name', label: 'Nombre', type: 'text' },
  { name: 'lastName', label: 'Apellido Paterno', type: 'text' },
  { name: 'middleName', label: 'Apellido Materno', type: 'text' },
  { name: 'curp', label: 'CURP', type: 'text' },
  { name: 'phone', label: 'Teléfono', type: 'text' },
  { name: 'sex', label: 'Sexo', type: 'text' },
  { name: 'birthday', label: 'Fecha de Nacimiento', type: 'date' },
  { name: 'placeOfBirth', label: 'Lugar de Nacimiento', type: 'text' },
  { name: 'is_Active', label: 'Activo', type: 'text' },
];

export default function EmployeesPage() {
  const [employees, setEmployees] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [editingEmployee, setEditingEmployee] = useState(null);
  const [formError, setFormError] = useState('');
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadEmployees();
  }, []);

  const loadEmployees = async () => {
    try {
      console.log('Cargando empleados...');
      setLoading(true);
      const response = await api.get('/admin/employee/');
      console.log('Empleados cargados:', response.data);
      setEmployees(response.data.data || []);
      setError('');
    } catch (err) {
      const errorMsg = err.response?.data?.message || err.response?.data?.detail || err.message || 'No se pudieron cargar los empleados.';
      console.error('Error al cargar empleados:', errorMsg);
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const handleOpenCreate = () => {
    setEditingEmployee(null);
    setFormError('');
    setDialogOpen(true);
  };

  const handleOpenEdit = (employee) => {
    setEditingEmployee(employee);
    setFormError('');
    setDialogOpen(true);
  };

  const handleCloseDialog = () => {
    setDialogOpen(false);
    setEditingEmployee(null);
    setFormError('');
  };

  const handleSubmit = async (formData) => {
    try {
      setSubmitting(true);
      setFormError('');
      
      const cleanData = {
        name: formData.name,
        lastName: formData.lastName,
        middleName: formData.middleName,
        curp: formData.curp,
        phone: formData.phone,
        sex: formData.sex,
        birthday: formData.birthday,
        placeOfBirth: formData.placeOfBirth,
        is_Active: formData.is_Active,
      };
      
      if (editingEmployee) {
        console.log('Actualizando empleado:', editingEmployee.id, cleanData);
        await api.patch(`/admin/employee/${editingEmployee.id}/`, cleanData);
        console.log('Empleado actualizado');
      } else {
        console.log('Creando empleado:', cleanData);
        await api.post('/admin/employee/', cleanData);
        console.log('Empleado creado');
      }
      
      await loadEmployees();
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
    if (window.confirm('¿Estás seguro de que deseas eliminar este empleado?')) {
      try {
        console.log('Eliminando empleado:', id);
        await api.delete(`/admin/employee/${id}/`);
        console.log('Empleado eliminado');
        await loadEmployees();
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
        <Typography variant="h4">Empleados</Typography>
        <Stack direction="row" spacing={1}>
          <Button variant="outlined" startIcon={<RefreshIcon />} onClick={loadEmployees}>
            Actualizar
          </Button>
          <Button variant="contained" startIcon={<AddIcon />} onClick={handleOpenCreate}>
            Agregar Empleado
          </Button>
        </Stack>
      </Stack>

      {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

      <TableContainer component={Paper}>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Nombre</TableCell>
              <TableCell>Apellido</TableCell>
              <TableCell>CURP</TableCell>
              <TableCell>Teléfono</TableCell>
              <TableCell>Sexo</TableCell>
              <TableCell>Nacimiento</TableCell>
              <TableCell>Activo</TableCell>
              <TableCell align="center">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {employees.length === 0 ? (
              <TableRow>
                <TableCell colSpan={7} align="center">
                  No hay empleados registrados.
                </TableCell>
              </TableRow>
            ) : (
              employees.map((employee) => (
                <TableRow key={employee.id}>
                  <TableCell>{employee.id}</TableCell>
                  <TableCell>{employee.name}</TableCell>
                  <TableCell>{employee.lastName}</TableCell>
                  <TableCell>{employee.curp}</TableCell>
                  <TableCell>{employee.phone}</TableCell>
                  <TableCell>{employee.sex}</TableCell>
                  <TableCell>{employee.birthday}</TableCell>
                  <TableCell>{employee.is_Active ? 'Sí' : 'No'}</TableCell>
                  <TableCell align="center">
                    <IconButton size="small" onClick={() => handleOpenEdit(employee)} color="primary">
                      <EditIcon />
                    </IconButton>
                    <IconButton size="small" onClick={() => handleDelete(employee.id)} color="error">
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
        title={editingEmployee ? 'Editar Empleado' : 'Crear Empleado'}
        fields={EMPLOYEE_FIELDS}
        initialValues={
          editingEmployee
            ? {
                name: editingEmployee.name || '',
                lastName: editingEmployee.lastName || '',
                middleName: editingEmployee.middleName || '',
                curp: editingEmployee.curp || '',
                phone: editingEmployee.phone || '',
                sex: editingEmployee.sex || '',
                birthday: editingEmployee.birthday || '',
                placeOfBirth: editingEmployee.placeOfBirth || '',
                is_Active: editingEmployee.is_Active || false,
              }
            : {
                name: '',
                lastName: '',
                middleName: '',
                curp: '',
                phone: '',
                sex: '',
                birthday: '',
                placeOfBirth: '',
                is_Active: false,
              }
        }
        onSubmit={handleSubmit}
        loading={submitting}
        error={formError}
      />
    </Box>
  );
}
