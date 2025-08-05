import React, { useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  TextField,
  Button,
  Grid,
  Card,
  CardContent,
  CardActions,
  Alert,
  Box,
  Chip,
  Link
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { Log } from '../logging_middleware.js';

const UrlShortener = () => {
  const [urls, setUrls] = useState([{ originalUrl: '', validity: 30, shortCode: '' }]);
  const [errors, setErrors] = useState([]);
  const [shortenedUrls, setShortenedUrls] = useState([]);
  const navigate = useNavigate();

  React.useEffect(() => {
    Log("frontend", "info", "component", "URL Shortener component mounted");
  }, []);

  const validateUrl = (url) => {
    try {
      new URL(url);
      return true;
    } catch {
      return false;
    }
  };

  const validateShortCode = (code) => {
    return /^[a-zA-Z0-9]{3,10}$/.test(code);
  };

  const handleUrlChange = (index, field, value) => {
    Log("frontend", "debug", "component", `Updating URL field: ${field} = ${value}`);
    
    const newUrls = [...urls];
    newUrls[index][field] = value;
    setUrls(newUrls);
  };

  const addUrlField = () => {
    if (urls.length < 5) {
      Log("frontend", "info", "component", "Adding new URL field");
      setUrls([...urls, { originalUrl: '', validity: 30, shortCode: '' }]);
    }
  };

  const removeUrlField = (index) => {
    Log("frontend", "info", "component", `Removing URL field at index: ${index}`);
    const newUrls = urls.filter((_, i) => i !== index);
    setUrls(newUrls);
  };

  const validateForm = () => {
    const newErrors = [];
    
    urls.forEach((url, index) => {
      if (!url.originalUrl.trim()) {
        newErrors.push(`URL ${index + 1}: Original URL is required`);
        Log("frontend", "error", "validation", `URL ${index + 1}: Original URL is required`);
      } else if (!validateUrl(url.originalUrl)) {
        newErrors.push(`URL ${index + 1}: Invalid URL format`);
        Log("frontend", "error", "validation", `URL ${index + 1}: Invalid URL format`);
      }
      
      if (url.shortCode && !validateShortCode(url.shortCode)) {
        newErrors.push(`URL ${index + 1}: Short code must be 3-10 alphanumeric characters`);
        Log("frontend", "error", "validation", `URL ${index + 1}: Invalid short code format`);
      }
      
      if (url.validity < 1 || url.validity > 1440) {
        newErrors.push(`URL ${index + 1}: Validity must be between 1 and 1440 minutes`);
        Log("frontend", "error", "validation", `URL ${index + 1}: Invalid validity period`);
      }
    });
    
    setErrors(newErrors);
    return newErrors.length === 0;
  };

  const generateShortCode = () => {
    return Math.random().toString(36).substring(2, 8);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    Log("frontend", "info", "component", "Submitting URL shortening form");
    
    if (!validateForm()) {
      Log("frontend", "error", "component", "Form validation failed");
      return;
    }

    try {
      const apiUrl = 'http://localhost:5000/shorturl';
      const results = [];
      
      // Process each URL sequentially to handle potential duplicate short codes
      for (let i = 0; i < urls.length; i++) {
        const url = urls[i];
        
        const payload = {
          url: url.originalUrl,
          validity: url.validity
        };
        
        if (url.shortCode) {
          payload.shortcode = url.shortCode;
        }
        
        Log("frontend", "info", "api", `Sending request to backend for URL ${i + 1}`);
        
        try {
          const response = await fetch(apiUrl, {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
          });
          
          const data = await response.json();
          
          if (response.ok) {
            // Extract short code from the shortLink URL
            const shortCode = data.shortLink.split('/').pop();
            
            results.push({
              originalUrl: url.originalUrl,
              shortCode: shortCode,
              shortUrl: data.shortLink,
              expiryDate: data.expiry,
              validity: url.validity
            });
            
            Log("frontend", "info", "component", `Successfully shortened URL ${i + 1} with code: ${shortCode}`);
          } else {
            throw new Error(data.error || 'Failed to shorten URL');
          }
        } catch (error) {
          Log("frontend", "error", "api", `Error shortening URL ${i + 1}: ${error.message}`);
          setErrors(prev => [...prev, `URL ${i + 1}: ${error.message}`]);
        }
      }

      if (results.length > 0) {
        setShortenedUrls(results);
        Log("frontend", "info", "component", `Successfully shortened ${results.length} URLs`);
        
        // Store in localStorage for statistics
        const existingUrls = JSON.parse(localStorage.getItem('shortenedUrls') || '[]');
        localStorage.setItem('shortenedUrls', JSON.stringify([...existingUrls, ...results]));
      }
    } catch (error) {
      Log("frontend", "error", "component", `Error shortening URLs: ${error.message}`);
      setErrors(['An error occurred while shortening URLs']);
    }
  };

  return (
    <Container maxWidth="md">
      <Typography variant="h4" gutterBottom align="center">
        URL Shortener
      </Typography>
      
      <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
        <Typography variant="h6" gutterBottom>
          Shorten URLs (Up to 5 URLs)
        </Typography>
        
        <form onSubmit={handleSubmit}>
          {urls.map((url, index) => (
            <Card key={index} sx={{ mb: 2, p: 2 }}>
              <CardContent>
                <Grid container spacing={2}>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Original URL"
                      value={url.originalUrl}
                      onChange={(e) => handleUrlChange(index, 'originalUrl', e.target.value)}
                      placeholder="https://example.com"
                      required
                    />
                  </Grid>
                  <Grid item xs={6}>
                    <TextField
                      fullWidth
                      label="Validity (minutes)"
                      type="number"
                      value={url.validity}
                      onChange={(e) => handleUrlChange(index, 'validity', parseInt(e.target.value) || 30)}
                      inputProps={{ min: 1, max: 1440 }}
                      helperText="Default: 30 minutes"
                    />
                  </Grid>
                  <Grid item xs={6}>
                    <TextField
                      fullWidth
                      label="Custom Short Code (optional)"
                      value={url.shortCode}
                      onChange={(e) => handleUrlChange(index, 'shortCode', e.target.value)}
                      placeholder="mycode123"
                      helperText="3-10 alphanumeric characters"
                    />
                  </Grid>
                </Grid>
              </CardContent>
              {urls.length > 1 && (
                <CardActions>
                  <Button 
                    color="error" 
                    onClick={() => removeUrlField(index)}
                    size="small"
                  >
                    Remove
                  </Button>
                </CardActions>
              )}
            </Card>
          ))}
          
          {errors.length > 0 && (
            <Alert severity="error" sx={{ mb: 2 }}>
              {errors.map((error, index) => (
                <div key={index}>{error}</div>
              ))}
            </Alert>
          )}
          
          <Box sx={{ display: 'flex', gap: 2, mb: 2 }}>
            <Button
              variant="contained"
              type="submit"
              disabled={urls.length === 0}
            >
              Shorten URLs
            </Button>
            
            {urls.length < 5 && (
              <Button
                variant="outlined"
                onClick={addUrlField}
              >
                Add Another URL
              </Button>
            )}
            
            <Button
              variant="text"
              onClick={() => navigate('/statistics')}
            >
              View Statistics
            </Button>
          </Box>
        </form>
      </Paper>

      {shortenedUrls.length > 0 && (
        <Paper elevation={3} sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            Shortened URLs
          </Typography>
          
          {shortenedUrls.map((url, index) => (
            <Card key={index} sx={{ mb: 2 }}>
              <CardContent>
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  Original URL:
                </Typography>
                <Typography variant="body1" sx={{ wordBreak: 'break-all', mb: 2 }}>
                  {url.originalUrl}
                </Typography>
                
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  Shortened URL:
                </Typography>
                <Link href={url.shortUrl} target="_blank" rel="noopener">
                  {url.shortUrl}
                </Link>
                
                <Box sx={{ mt: 2, display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                  <Chip 
                    label={`Expires: ${new Date(url.expiryDate).toLocaleString()}`}
                    color="warning"
                    size="small"
                  />
                  <Chip 
                    label={`Validity: ${url.validity} minutes`}
                    color="info"
                    size="small"
                  />
                  <Chip 
                    label={`Code: ${url.shortCode}`}
                    color="primary"
                    size="small"
                  />
                </Box>
              </CardContent>
            </Card>
          ))}
        </Paper>
      )}
    </Container>
  );
};

export default UrlShortener;