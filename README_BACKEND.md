# URL Shortener Microservice

This is a HTTP URL Shortener Microservice that provides core URL shortening functionality along with basic analytical capabilities for the shortened links.

## Features

- Create shortened URLs with custom or auto-generated short codes
- Set validity periods for shortened URLs (1-1440 minutes)
- Redirect to original URLs when accessing a short URL
- Track and view statistics for shortened URLs
- Mandatory logging integration with the provided logging middleware

## API Endpoints

### Create Short URL

- **Description**: Creates a new shortened URL
- **Method**: POST
- **Route**: `/shorturl`
- **Request Body**:
  ```json
  {
    "url": "https://very-very-very-long-and-descriptive-subdomain-that-goes-on-and-on.somedomain.com/additional/directory/levels/for/more/length/really-long-page",
    "validity": 30,
    "shortcode": "abcd1"
  }
  ```
  - `url` (string, required): The original long URL to be shortened
  - `validity` (integer, optional): The duration in minutes for which the short link remains valid (defaults to 30 minutes)
  - `shortcode` (string, optional): A custom short code (3-10 alphanumeric characters)

- **Expected Response (Status Code: 201)**:
  ```json
  {
    "shortLink": "http://hostname:port/abcd1",
    "expiry": "2023-04-01T10:30:00.000Z"
  }
  ```

### Redirect to Original URL

- **Description**: Redirects to the original URL when a short URL is accessed
- **Method**: GET
- **Route**: `/:shortCode`
- **Response**: Redirects to the original URL if valid, otherwise returns an error

### Retrieve Short URL Statistics

- **Description**: Retrieves usage statistics for a specific shortened URL
- **Method**: GET
- **Route**: `/shorturl/:shortCode/stats`
- **Response**: JSON object containing statistics related to the specified shortened URL
  ```json
  {
    "originalUrl": "https://example.com/long-url",
    "shortCode": "abcd1",
    "created": "2023-04-01T09:30:00.000Z",
    "expiry": "2023-04-01T10:30:00.000Z",
    "totalClicks": 42,
    "clickDetails": [
      {
        "timestamp": "2023-04-01T09:35:00.000Z",
        "referrer": "direct",
        "user_agent": "Mozilla/5.0...",
        "ip": "192.168.1.1"
      },
      // More click details...
    ]
  }
  ```

## Setup and Installation

1. Install the required dependencies:
   ```
   pip install -r requirements_backend.txt
   ```

2. Run the application:
   ```
   python url_shortener_backend.py
   ```

3. The server will start on port 5000 by default. You can change this by setting the `PORT` environment variable.

## Integration with Frontend

The backend is designed to work with the provided React frontend. The frontend makes API calls to the backend to create shortened URLs and view statistics.

## Error Handling

The API implements robust error handling for various scenarios:
- Invalid URL format
- Invalid short code format
- Non-existent short codes
- Expired short URLs
- Duplicate short codes

## Logging

The application uses the provided logging middleware to log all API activities. Logs are sent to the evaluation service and also printed locally.