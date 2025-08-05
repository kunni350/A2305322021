from logging_middleware import LoggingMiddleware

def test_logging_corrected():
    """Test the logging middleware with correct package names"""
    
    # Use the auth token from the successful authentication
    auth_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJrczExMjIzcmRAZ21haWwuY29tIiwiZXhwIjoxNzU0Mzc0NDA2LCJpYXQiOjE3NTQzNzM1MDYsImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiIxZGM5ZmMwOS0yMTA0LTRiYTAtOTIwZi05MGZjMTM2NmU2N2YiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJrdW5hbCBzaGFybWEiLCJzdWIiOiJjZDQyYzZhYS0zY2Y5LTQxZTUtYjA0YS0wMDFiMjFjODgxNDYifSwiZW1haWwiOiJrczExMjIzcmRAZ21haWwuY29tIiwibmFtZSI6Imt1bmFsIHNoYXJtYSIsInJvbGxObyI6ImFhMWJiIiwiYWNjZXNzQ29kZSI6Inl2aGRkYSIsImNsaWVudElEIjoiY2Q0MmM2YWEtM2NmOS00MWU1LWIwNGEtMDAxYjIxYzg4MTQ2IiwiY2xpZW50U2VjcmV0IjoiZUhRQWR6YkZVZlRWeE1QViJ9.PKOUcc5Y_pXQWEqlLt0rSv2mLJmXvSXkrfExVHLmYTc"
    
    # Create logger with auth token
    logger = LoggingMiddleware(auth_token=auth_token)
    
    print("🧪 Testing Logging Middleware with Correct Package Names")
    print("=" * 60)
    
    # Backend packages (from documentation)
    backend_packages = ["cache", "controller", "cron_job", "db", "domain", "handler", "repository", "route", "service"]
    
    # Frontend packages (from documentation)
    frontend_packages = ["component", "hook", "page", "state", "style"]
    
    # Shared packages (from documentation)
    shared_packages = ["auth", "config", "middleware", "utils"]
    
    print("\n📋 Backend Tests:")
    for package in backend_packages[:3]:  # Test first 3 packages
        result = logger.log("backend", "info", package, f"Testing {package} package")
        print(f"✅ {package}: {result['success']}")
    
    print("\n🖥️ Frontend Tests:")
    for package in frontend_packages[:3]:  # Test first 3 packages
        result = logger.log("frontend", "info", package, f"Testing {package} package")
        print(f"✅ {package}: {result['success']}")
    
    print("\n🔄 Shared Package Tests:")
    for package in shared_packages:
        # Test with backend
        result_backend = logger.log("backend", "info", package, f"Testing {package} with backend")
        print(f"✅ {package} (backend): {result_backend['success']}")
        
        # Test with frontend
        result_frontend = logger.log("frontend", "info", package, f"Testing {package} with frontend")
        print(f"✅ {package} (frontend): {result_frontend['success']}")
    
    print("\n✅ Logging middleware test with correct packages completed!")

if __name__ == "__main__":
    test_logging_corrected() 