import { Dialog, DialogTitle, DialogContent, DialogActions, TextField, Button, Alert } from '@mui/material';
import { useState, useEffect } from 'react';

export default function FormDialog({ open, onClose, title, onSubmit, fields, initialValues, loading, error }) {
  const [formData, setFormData] = useState(initialValues);

  useEffect(() => {
    if (open) {
      setFormData(initialValues);
    }
  }, [open, initialValues]);

  const handleChange = (event) => {
    const { name, value } = event.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async () => {
    // Solo enviar datos que fueron modificados
    const changedData = {};
    Object.keys(formData).forEach(key => {
      if (formData[key] !== initialValues[key]) {
        changedData[key] = formData[key];
      }
    });
    await onSubmit(changedData.length === 0 ? formData : changedData);
  };

  return (
    <Dialog open={open} onClose={onClose} maxWidth="sm" fullWidth>
      <DialogTitle>{title}</DialogTitle>
      <DialogContent sx={{ pt: 2 }}>
        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
        {fields.map(field => (
          <TextField
            key={field.name}
            fullWidth
            label={field.label}
            name={field.name}
            type={field.type || 'text'}
            value={formData[field.name] || ''}
            onChange={handleChange}
            margin="normal"
            disabled={loading}
            multiline={field.multiline}
            rows={field.rows}
          />
        ))}
      </DialogContent>
      <DialogActions>
        <Button onClick={onClose} disabled={loading}>Cancelar</Button>
        <Button onClick={handleSubmit} variant="contained" disabled={loading}>
          {loading ? 'Guardando...' : 'Guardar'}
        </Button>
      </DialogActions>
    </Dialog>
  );
}
