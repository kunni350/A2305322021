import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Box, Typography, CircularProgress, Alert } from '@mui/material';
import { Log } from '../logging_middleware.js';

const UrlRedirect = () => {
  const { shortCode } = useParams();
  const navigate = useNavigate();
  const [error, setError] = useState(null);
  
  useEffect(() => {
    Log("frontend", "info", "component", `UrlRedirect component mounted for code: ${shortCode}`);
    redirectToOriginalUrl();
  }, [shortCode]);

  const redirectToOriginalUrl = async () => {
    try {
      // Instead of using localStorage, we'll redirect to the backend API
      // The backend will handle the redirect, tracking, and validation
      
      Log("frontend", "info", "api", `Redirecting to backend for short code: ${shortCode}`);
      
      // We don't need to make a fetch request here since we're redirecting the browser
      // directly to the backend URL which will handle the redirect
      
      // Construct the backend URL for redirection
      const backendUrl = `http://localhost:5000/${shortCode}`;
      
      // Redirect to the backend URL
      window.location.href = backendUrl;
      
      // Note: The code below this point won't execute due to the redirect,
      // but we'll keep it for completeness
      
      Log("frontend", "info", "component", `Redirected to backend for ${shortCode}`);
    } catch (error) {
      Log("frontend", "error", "component", `Error during redirect: ${error.message}`);
      setError(`Error during redirect: ${error.message}`);
    }
  };

  return (
    <Box sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center', mt: 4 }}>
      {error ? (
        <Alert severity="error" sx={{ width: '100%', maxWidth: 600, mb: 2 }}>
          {error}
        </Alert>
      ) : (
        <>
          <CircularProgress size={60} />
          <Typography variant="h6" sx={{ mt: 2 }}>
            Redirecting...
          </Typography>
        </>
      )}
    </Box>
  );
};

export default UrlRedirect;