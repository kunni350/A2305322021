"""
Example usage of the Logging Middleware
This demonstrates how to integrate logging throughout your application
"""

from logging_middleware import Log, log_error, log_info, log_warn, log_fatal, log_debug

def user_registration_example():
    """Example of logging during user registration"""
    print("📝 User Registration Example")
    
    # Start registration
    Log("backend", "info", "registration", "User registration flow started")
    
    try:
        # Validate email
        email = "user@example.com"
        if "@" in email:
            Log("backend", "info", "validation", "Email format validated successfully")
        else:
            Log("backend", "error", "validation", "Invalid email format provided")
            return
        
        # Check if user exists
        user_exists = False
        if user_exists:
            Log("backend", "warn", "registration", "User already exists")
            return
        else:
            Log("backend", "info", "registration", "User does not exist, proceeding with registration")
        
        # Save to database
        Log("backend", "info", "database", "Saving user data to database")
        # Simulate database operation
        if True:  # Success
            Log("backend", "info", "database", "User data saved successfully")
        else:
            Log("backend", "fatal", "database", "Critical database error during user save")
            return
        
        # Send welcome email
        Log("backend", "info", "email", "Sending welcome email to user")
        Log("backend", "info", "registration", "User registration completed successfully")
        
    except Exception as e:
        Log("backend", "error", "registration", f"Unexpected error during registration: {str(e)}")

def authentication_example():
    """Example of logging during authentication"""
    print("\n🔐 Authentication Example")
    
    Log("backend", "info", "auth", "Authentication request received")
    
    try:
        # Validate credentials
        username = "user"
        password = "password"
        
        Log("backend", "debug", "auth", "Validating user credentials")
        
        if username and password:
            Log("backend", "info", "validation", "Credentials format validated")
        else:
            Log("backend", "error", "validation", "Missing username or password")
            return
        
        # Check database
        user_found = True
        if user_found:
            Log("backend", "info", "database", "User found in database")
        else:
            Log("backend", "error", "auth", "User not found in database")
            return
        
        # Generate token
        Log("backend", "info", "auth", "Generating JWT token")
        Log("backend", "info", "auth", "Authentication successful")
        
    except Exception as e:
        Log("backend", "error", "auth", f"Authentication error: {str(e)}")

def api_request_example():
    """Example of logging during API requests"""
    print("\n🌐 API Request Example")
    
    Log("backend", "info", "api", "API request received")
    
    try:
        # Parse request
        Log("backend", "debug", "api", "Parsing request parameters")
        
        # Validate request
        request_valid = True
        if request_valid:
            Log("backend", "info", "validation", "Request validation passed")
        else:
            Log("backend", "error", "validation", "Request validation failed")
            return
        
        # Process request
        Log("backend", "info", "api", "Processing API request")
        
        # Return response
        Log("backend", "info", "api", "API request completed successfully")
        
    except Exception as e:
        Log("backend", "error", "api", f"API request error: {str(e)}")

def error_handling_example():
    """Example of logging during error handling"""
    print("\n❌ Error Handling Example")
    
    try:
        # Simulate an error
        Log("backend", "info", "handler", "Starting data processing")
        
        # Simulate a type error
        data = "string_data"
        if isinstance(data, bool):
            Log("backend", "info", "handler", "Data type validation passed")
        else:
            Log("backend", "error", "handler", "received string, expected bool")
        
        # Simulate a database error
        db_connection = False
        if not db_connection:
            Log("backend", "fatal", "db", "Critical database connection failure.")
        
    except Exception as e:
        Log("backend", "error", "handler", f"Unexpected error in handler: {str(e)}")

def frontend_example():
    """Example of logging from frontend"""
    print("\n🖥️ Frontend Example")
    
    # User interaction
    Log("frontend", "info", "ui", "User clicked login button")
    
    # Form validation
    Log("frontend", "debug", "validation", "Validating form data")
    
    # API call
    Log("frontend", "info", "api", "Making API call to backend")
    
    # Response handling
    Log("frontend", "info", "ui", "Received response from backend")
    
    # Error handling
    Log("frontend", "error", "ui", "Failed to load user profile data")

if __name__ == "__main__":
    print("🚀 Logging Middleware Examples")
    print("=" * 50)
    
    user_registration_example()
    authentication_example()
    api_request_example()
    error_handling_example()
    frontend_example()
    
    print("\n✅ All examples completed!") 