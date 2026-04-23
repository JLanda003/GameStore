import React from 'react';
import { Box } from '@mui/material';

const TetrisPage = () => {
  return (
    <Box sx={{ width: '100%', height: '100vh', display: 'flex', justifyContent: 'center', alignItems: 'center' }}>
      <iframe
        src="/tetris/game.html"
        title="PokeTetris"
        style={{ width: '100%', height: '100%', border: 'none' }}
        allowFullScreen
      />
    </Box>
  );
};

export default TetrisPage;