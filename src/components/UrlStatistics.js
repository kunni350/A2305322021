import React, { useState, useEffect } from 'react';
import {
  Container,
  Paper,
  Typography,
  Card,
  CardContent,
  Grid,
  Chip,
  Link,
  Box,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Alert
} from '@mui/material';
import { useNavigate } from 'react-router-dom';
import { Log } from '../logging_middleware.js';

const UrlStatistics = () => {
  const [shortenedUrls, setShortenedUrls] = useState([]);
  const [filteredUrls, setFilteredUrls] = useState([]);
  const [filter, setFilter] = useState('all'); // all, active, expired
  const navigate = useNavigate();

  useEffect(() => {
    Log("frontend", "info", "component", "URL Statistics component mounted");
    loadShortenedUrls();
  }, []);

  useEffect(() => {
    filterUrls();
  }, [shortenedUrls, filter]);

  const loadShortenedUrls = () => {
    try {
      // First load URLs from localStorage for the list view
      const storedUrls = JSON.parse(localStorage.getItem('shortenedUrls') || '[]');
      setShortenedUrls(storedUrls);
      Log("frontend", "info", "component", `Loaded ${storedUrls.length} shortened URLs from storage`);
      
      // For each URL, fetch the latest statistics from the backend
      storedUrls.forEach(async (url) => {
        try {
          await fetchUrlStatistics(url.shortCode);
        } catch (error) {
          Log("frontend", "error", "api", `Failed to fetch statistics for ${url.shortCode}: ${error.message}`);
        }
      });
    } catch (error) {
      Log("frontend", "error", "component", `Error loading shortened URLs: ${error.message}`);
    }
  };
  
  const fetchUrlStatistics = async (shortCode) => {
    try {
      Log("frontend", "info", "api", `Fetching statistics for short code: ${shortCode}`);
      const response = await fetch(`http://localhost:5000/shorturl/${shortCode}/stats`);
      
      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to fetch statistics');
      }
      
      const data = await response.json();
      
      // Update the URL in the state with the latest statistics
      setShortenedUrls(prev => prev.map(url => {
        if (url.shortCode === shortCode) {
          return {
            ...url,
            originalUrl: data.originalUrl,
            totalClicks: data.totalClicks,
            clickDetails: data.clickDetails,
            // Keep the existing shortUrl from localStorage
            shortUrl: url.shortUrl,
            // Update expiry date from backend
            expiryDate: data.expiry
          };
        }
        return url;
      }));
      
      Log("frontend", "info", "api", `Successfully fetched statistics for ${shortCode}`);
      return data;
    } catch (error) {
      Log("frontend", "error", "api", `Error fetching statistics: ${error.message}`);
      throw error;
    }
  };

  const filterUrls = () => {
    const now = new Date();
    let filtered = [...shortenedUrls];

    switch (filter) {
      case 'active':
        filtered = shortenedUrls.filter(url => new Date(url.expiryDate) > now);
        break;
      case 'expired':
        filtered = shortenedUrls.filter(url => new Date(url.expiryDate) <= now);
        break;
      default:
        filtered = shortenedUrls;
    }

    setFilteredUrls(filtered);
    Log("frontend", "debug", "component", `Filtered URLs: ${filtered.length} URLs (filter: ${filter})`);
  };

  const getClickData = (shortCode) => {
    // Find the URL in our state that has the latest statistics from the backend
    const url = shortenedUrls.find(u => u.shortCode === shortCode);
    
    if (url && url.clickDetails) {
      return { 
        totalClicks: url.totalClicks || 0, 
        clickData: url.clickDetails.map(click => ({
          timestamp: click.timestamp,
          source: click.referrer || 'Direct',
          userAgent: click.user_agent,
          ip: click.ip
        }))
      };
    }
    
    // Return empty data if we don't have statistics yet
    return { totalClicks: 0, clickData: [] };
  };

  const isExpired = (expiryDate) => {
    return new Date(expiryDate) <= new Date();
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleString();
  };

  const handleUrlClick = (shortCode) => {
    Log("frontend", "info", "component", `User clicked on short code: ${shortCode}`);
    navigate(`/${shortCode}`);
  };

  const clearExpiredUrls = () => {
    const now = new Date();
    const activeUrls = shortenedUrls.filter(url => new Date(url.expiryDate) > now);
    localStorage.setItem('shortenedUrls', JSON.stringify(activeUrls));
    setShortenedUrls(activeUrls);
    Log("frontend", "info", "component", "Cleared expired URLs");
  };

  return (
    <Container maxWidth="lg">
      <Typography variant="h4" gutterBottom align="center">
        URL Shortener Statistics
      </Typography>

      <Paper elevation={3} sx={{ p: 3, mb: 3 }}>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
          <Typography variant="h6">
            All Shortened URLs ({filteredUrls.length})
          </Typography>
          
          <Box sx={{ display: 'flex', gap: 1 }}>
            <Button
              variant={filter === 'all' ? 'contained' : 'outlined'}
              onClick={() => setFilter('all')}
              size="small"
            >
              All
            </Button>
            <Button
              variant={filter === 'active' ? 'contained' : 'outlined'}
              onClick={() => setFilter('active')}
              size="small"
            >
              Active
            </Button>
            <Button
              variant={filter === 'expired' ? 'contained' : 'outlined'}
              onClick={() => setFilter('expired')}
              size="small"
            >
              Expired
            </Button>
            <Button
              variant="outlined"
              onClick={clearExpiredUrls}
              size="small"
              color="error"
            >
              Clear Expired
            </Button>
            <Button
              variant="text"
              onClick={() => navigate('/')}
              size="small"
            >
              Back to Shortener
            </Button>
          </Box>
        </Box>

        {filteredUrls.length === 0 ? (
          <Alert severity="info">
            No shortened URLs found. {filter !== 'all' && `No ${filter} URLs available.`}
          </Alert>
        ) : (
          <TableContainer>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>Short Code</TableCell>
                  <TableCell>Original URL</TableCell>
                  <TableCell>Shortened URL</TableCell>
                  <TableCell>Created</TableCell>
                  <TableCell>Expires</TableCell>
                  <TableCell>Validity</TableCell>
                  <TableCell>Status</TableCell>
                  <TableCell>Clicks</TableCell>
                  <TableCell>Actions</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {filteredUrls.map((url, index) => {
                  const clickData = getClickData(url.shortCode);
                  const expired = isExpired(url.expiryDate);
                  
                  return (
                    <TableRow key={index}>
                      <TableCell>
                        <Chip 
                          label={url.shortCode}
                          color="primary"
                          size="small"
                        />
                      </TableCell>
                      <TableCell>
                        <Typography variant="body2" sx={{ wordBreak: 'break-all', maxWidth: 200 }}>
                          {url.originalUrl}
                        </Typography>
                      </TableCell>
                      <TableCell>
                        <Link 
                          href={url.shortUrl}
                          target="_blank"
                          rel="noopener"
                          onClick={() => handleUrlClick(url.shortCode)}
                        >
                          {url.shortUrl}
                        </Link>
                      </TableCell>
                      <TableCell>
                        <Typography variant="body2">
                          {formatDate(url.expiryDate)}
                        </Typography>
                      </TableCell>
                      <TableCell>
                        <Typography variant="body2">
                          {formatDate(url.expiryDate)}
                        </Typography>
                      </TableCell>
                      <TableCell>
                        <Chip 
                          label={`${url.validity} min`}
                          size="small"
                          color="info"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip 
                          label={expired ? 'Expired' : 'Active'}
                          color={expired ? 'error' : 'success'}
                          size="small"
                        />
                      </TableCell>
                      <TableCell>
                        <Chip 
                          label={`${clickData.totalClicks} clicks`}
                          size="small"
                          color="secondary"
                        />
                      </TableCell>
                      <TableCell>
                        <Button
                          size="small"
                          onClick={() => handleUrlClick(url.shortCode)}
                        >
                          Visit
                        </Button>
                      </TableCell>
                    </TableRow>
                  );
                })}
              </TableBody>
            </Table>
          </TableContainer>
        )}
      </Paper>

      {filteredUrls.length > 0 && (
        <Paper elevation={3} sx={{ p: 3 }}>
          <Typography variant="h6" gutterBottom>
            Detailed Click Analytics
          </Typography>
          
          {filteredUrls.slice(0, 3).map((url, index) => {
            const clickData = getClickData(url.shortCode);
            
            return (
              <Card key={index} sx={{ mb: 2 }}>
                <CardContent>
                  <Typography variant="subtitle1" gutterBottom>
                    {url.shortCode} - {clickData.totalClicks} total clicks
                  </Typography>
                  
                  <Grid container spacing={2}>
                    <Grid item xs={12} md={6}>
                      <Typography variant="body2" color="text.secondary" gutterBottom>
                        Recent Clicks:
                      </Typography>
                      {clickData.clickData.slice(0, 5).map((click, clickIndex) => (
                        <Box key={clickIndex} sx={{ mb: 1, pl: 2 }}>
                          <Typography variant="body2">
                            {formatDate(click.timestamp)} - {click.source} - {click.location}
                          </Typography>
                        </Box>
                      ))}
                    </Grid>
                    
                    <Grid item xs={12} md={6}>
                      <Typography variant="body2" color="text.secondary" gutterBottom>
                        Click Sources:
                      </Typography>
                      {Object.entries(
                        clickData.clickData.reduce((acc, click) => {
                          acc[click.source] = (acc[click.source] || 0) + 1;
                          return acc;
                        }, {})
                      ).map(([source, count]) => (
                        <Chip 
                          key={source}
                          label={`${source}: ${count}`}
                          size="small"
                          sx={{ mr: 1, mb: 1 }}
                        />
                      ))}
                    </Grid>
                  </Grid>
                </CardContent>
              </Card>
            );
          })}
        </Paper>
      )}
    </Container>
  );
};

export default UrlStatistics;