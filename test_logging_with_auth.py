from logging_middleware import LoggingMiddleware

def test_logging_with_auth():
    """Test the logging middleware with authentication"""
    
    # Use the auth token from the successful authentication
    auth_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJNYXBDbGFpbXMiOnsiYXVkIjoiaHR0cDovLzIwLjI0NC41Ni4xNDQvZXZhbHVhdGlvbi1zZXJ2aWNlIiwiZW1haWwiOiJrczExMjIzcmRAZ21haWwuY29tIiwiZXhwIjoxNzU0Mzc0NDA2LCJpYXQiOjE3NTQzNzM1MDYsImlzcyI6IkFmZm9yZCBNZWRpY2FsIFRlY2hub2xvZ2llcyBQcml2YXRlIExpbWl0ZWQiLCJqdGkiOiIxZGM5ZmMwOS0yMTA0LTRiYTAtOTIwZi05MGZjMTM2NmU2N2YiLCJsb2NhbGUiOiJlbi1JTiIsIm5hbWUiOiJrdW5hbCBzaGFybWEiLCJzdWIiOiJjZDQyYzZhYS0zY2Y5LTQxZTUtYjA0YS0wMDFiMjFjODgxNDYifSwiZW1haWwiOiJrczExMjIzcmRAZ21haWwuY29tIiwibmFtZSI6Imt1bmFsIHNoYXJtYSIsInJvbGxObyI6ImFhMWJiIiwiYWNjZXNzQ29kZSI6Inl2aGRkYSIsImNsaWVudElEIjoiY2Q0MmM2YWEtM2NmOS00MWU1LWIwNGEtMDAxYjIxYzg4MTQ2IiwiY2xpZW50U2VjcmV0IjoiZUhRQWR6YkZVZlRWeE1QViJ9.PKOUcc5Y_pXQWEqlLt0rSv2mLJmXvSXkrfExVHLmYTc"
    
    # Create logger with auth token
    logger = LoggingMiddleware(auth_token=auth_token)
    
    print("🧪 Testing Logging Middleware with Authentication")
    print("=" * 60)
    
    # Test 1: Error in handler (from the example)
    print("\n1. Testing error in handler...")
    result1 = logger.log("backend", "error", "handler", "received string, expected bool")
    print(f"Result: {result1}")
    
    # Test 2: Fatal error in database (from the example)
    print("\n2. Testing fatal error in database...")
    result2 = logger.log("backend", "fatal", "db", "Critical database connection failure.")
    print(f"Result: {result2}")
    
    # Test 3: Info message
    print("\n3. Testing info message...")
    result3 = logger.log("backend", "info", "auth", "User authentication successful")
    print(f"Result: {result3}")
    
    # Test 4: Warning message
    print("\n4. Testing warning message...")
    result4 = logger.log("frontend", "warn", "ui", "Slow response time detected")
    print(f"Result: {result4}")
    
    # Test 5: Debug message
    print("\n5. Testing debug message...")
    result5 = logger.log("backend", "debug", "api", "Processing request parameters")
    print(f"Result: {result5}")
    
    print("\n✅ Logging middleware test with authentication completed!")

if __name__ == "__main__":
    test_logging_with_auth() 