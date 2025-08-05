from logging_middleware import Log, log_error, log_fatal, log_info, log_warn, log_debug

def test_logging_middleware():
    """Test the logging middleware with various scenarios"""
    
    print("🧪 Testing Logging Middleware")
    print("=" * 50)
    
    # Test 1: Error in handler (from the example)
    print("\n1. Testing error in handler...")
    result1 = Log("backend", "error", "handler", "received string, expected bool")
    print(f"Result: {result1}")
    
    # Test 2: Fatal error in database (from the example)
    print("\n2. Testing fatal error in database...")
    result2 = Log("backend", "fatal", "db", "Critical database connection failure.")
    print(f"Result: {result2}")
    
    # Test 3: Info message
    print("\n3. Testing info message...")
    result3 = log_info("backend", "auth", "User authentication successful")
    print(f"Result: {result3}")
    
    # Test 4: Warning message
    print("\n4. Testing warning message...")
    result4 = log_warn("frontend", "ui", "Slow response time detected")
    print(f"Result: {result4}")
    
    # Test 5: Debug message
    print("\n5. Testing debug message...")
    result5 = log_debug("backend", "api", "Processing request parameters")
    print(f"Result: {result5}")
    
    # Test 6: Frontend error
    print("\n6. Testing frontend error...")
    result6 = log_error("frontend", "validation", "Invalid form data submitted")
    print(f"Result: {result6}")
    
    print("\n✅ Logging middleware test completed!")

def simulate_real_world_scenarios():
    """Simulate real-world logging scenarios"""
    
    print("\n🌍 Simulating Real-World Scenarios")
    print("=" * 50)
    
    # Scenario 1: User registration
    print("\n📝 User Registration Flow:")
    Log("backend", "info", "registration", "User registration initiated")
    Log("backend", "info", "validation", "Email format validated successfully")
    Log("backend", "info", "database", "User data saved to database")
    Log("backend", "info", "email", "Welcome email sent to user")
    
    # Scenario 2: Authentication flow
    print("\n🔐 Authentication Flow:")
    Log("backend", "info", "auth", "User login attempt")
    Log("backend", "info", "validation", "Credentials validated")
    Log("backend", "info", "auth", "JWT token generated")
    Log("backend", "info", "session", "User session created")
    
    # Scenario 3: Error handling
    print("\n❌ Error Handling:")
    Log("backend", "error", "api", "Invalid API endpoint requested")
    Log("backend", "warn", "database", "Database connection pool running low")
    Log("frontend", "error", "ui", "Failed to load user profile data")
    
    print("\n✅ Real-world scenarios completed!")

if __name__ == "__main__":
    test_logging_middleware()
    simulate_real_world_scenarios() 