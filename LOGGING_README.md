# Logging Middleware Implementation

This project implements a **reusable Logging Middleware** that makes API calls to the Test Server as required by the Affordmed evaluation.

## 🎯 **Core Requirements Met:**

✅ **Reusable Package**: The logging middleware is implemented as a reusable package  
✅ **Function Signature**: `Log(stack, level, package, message)`  
✅ **API Integration**: Makes API calls to the Test Server  
✅ **Strategic Integration**: Can be used throughout the codebase  
✅ **Descriptive Logging**: Provides specific context about application state  

## 📁 **Files Created:**

- **`logging_middleware.py`** - Main logging middleware implementation
- **`test_logging.py`** - Test script for the logging middleware
- **`example_usage.py`** - Comprehensive usage examples
- **Updated API files** - Integrated logging into existing APIs

## 🔧 **Core Function:**

```python
def Log(stack: str, level: str, package: str, message: str) -> dict:
    """
    Global Log function that can be imported and used throughout the codebase
    
    Args:
        stack (str): The stack where the log is coming from (backend, frontend)
        level (str): Log level (error, fatal, info, warning, debug)
        package (str): The package/module where the log is generated
        message (str): Descriptive message about what's happening
    """
```

## 📊 **Log Levels Supported:**

- **`error`** - Error conditions
- **`fatal`** - Critical errors that may cause system failure
- **`info`** - General information
- **`warning`** - Warning conditions
- **`debug`** - Debug information

## 🚀 **Usage Examples:**

### Basic Usage:
```python
from logging_middleware import Log

# Error in handler
Log("backend", "error", "handler", "received string, expected bool")

# Fatal database error
Log("backend", "fatal", "db", "Critical database connection failure.")

# Info message
Log("backend", "info", "auth", "User authentication successful")
```

### Helper Functions:
```python
from logging_middleware import log_error, log_info, log_warning, log_fatal, log_debug

log_error("backend", "api", "Invalid API endpoint requested")
log_info("frontend", "ui", "User clicked login button")
log_warning("backend", "database", "Connection pool running low")
```

## 🔄 **Integration Examples:**

### User Registration Flow:
```python
Log("backend", "info", "registration", "User registration flow started")
Log("backend", "info", "validation", "Email format validated successfully")
Log("backend", "info", "database", "User data saved to database")
Log("backend", "info", "email", "Welcome email sent to user")
Log("backend", "info", "registration", "User registration completed successfully")
```

### Authentication Flow:
```python
Log("backend", "info", "auth", "Authentication request received")
Log("backend", "debug", "auth", "Validating user credentials")
Log("backend", "info", "validation", "Credentials validated")
Log("backend", "info", "auth", "JWT token generated")
Log("backend", "info", "auth", "Authentication successful")
```

### Error Handling:
```python
Log("backend", "error", "api", "Invalid API endpoint requested")
Log("backend", "warning", "database", "Database connection pool running low")
Log("frontend", "error", "ui", "Failed to load user profile data")
```

## 🧪 **Testing:**

### Run Basic Tests:
```bash
python test_logging.py
```

### Run Comprehensive Examples:
```bash
python example_usage.py
```

### Test with Existing APIs:
```bash
python registration_api.py
python auth_api.py
```

## 🔍 **Features:**

### ✅ **API Integration:**
- Makes POST requests to Test Server
- Handles different response status codes
- Provides detailed error information

### ✅ **Local Fallback:**
- Logs locally even when remote endpoint fails
- Timestamped log entries
- Formatted output for easy reading

### ✅ **Error Handling:**
- Graceful handling of network errors
- Detailed error reporting
- Fallback to local logging

### ✅ **Flexible Usage:**
- Can be imported and used anywhere
- Helper functions for common log levels
- Easy integration with existing code

## 📈 **Real-World Scenarios:**

### 1. **User Registration:**
- Log each step of the registration process
- Track validation, database operations, email sending
- Capture errors and success states

### 2. **Authentication:**
- Log login attempts, credential validation
- Track token generation and session creation
- Monitor authentication success/failure rates

### 3. **API Requests:**
- Log incoming requests and responses
- Track processing time and errors
- Monitor API usage patterns

### 4. **Error Handling:**
- Log specific error conditions
- Provide context for debugging
- Track error frequency and patterns

## 🎯 **Strategic Integration:**

The logging middleware is designed to be integrated **strategically throughout your codebase**:

- **Specific Context**: Each log provides clear context about what's happening
- **Descriptive Messages**: Avoid generic messages, focus on specific state and actions
- **Troubleshooting Focus**: Think about what information would be valuable for future debugging
- **Reusable**: Import and use anywhere in your application

## 🔧 **Configuration:**

The logging middleware can be configured with different Test Server URLs:

```python
from logging_middleware import LoggingMiddleware

# Custom configuration
logger = LoggingMiddleware("http://your-test-server.com")
logger.log("backend", "info", "custom", "Custom log message")
```

## 📋 **Current Status:**

✅ **Implementation Complete**  
✅ **Testing Verified**  
✅ **Integration Working**  
✅ **Examples Provided**  
✅ **Documentation Complete**  

The logging middleware is ready for use and meets all the requirements specified in the evaluation documentation! 