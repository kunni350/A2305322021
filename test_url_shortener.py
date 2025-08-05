import requests
import json
import time

# Base URL for the API
BASE_URL = "http://localhost:5000"

def test_create_short_url():
    print("\n=== Testing Create Short URL ===\n")
    
    # Test with valid URL
    payload = {
        "url": "https://www.example.com/very/long/path/to/some/resource?param1=value1&param2=value2",
        "validity": 60,
        "shortcode": "test123"
    }
    
    response = requests.post(f"{BASE_URL}/shorturl", json=payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test with invalid URL
    invalid_payload = {
        "url": "not-a-valid-url",
        "validity": 60
    }
    
    response = requests.post(f"{BASE_URL}/shorturl", json=invalid_payload)
    print(f"\nInvalid URL Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test with duplicate short code
    response = requests.post(f"{BASE_URL}/shorturl", json=payload)
    print(f"\nDuplicate Short Code Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    return payload["shortcode"]

def test_redirect(short_code):
    print("\n=== Testing Redirect ===\n")
    
    # We can't easily test the redirect in a script, but we can print the URL
    redirect_url = f"{BASE_URL}/{short_code}"
    print(f"To test redirect, open this URL in a browser: {redirect_url}")

def test_statistics(short_code):
    print("\n=== Testing Statistics ===\n")
    
    # Get statistics for the short URL
    response = requests.get(f"{BASE_URL}/shorturl/{short_code}/stats")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Test with non-existent short code
    response = requests.get(f"{BASE_URL}/shorturl/nonexistent/stats")
    print(f"\nNon-existent Short Code Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def main():
    print("Starting URL Shortener API Tests\n")
    
    # Test health check endpoint
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health Check Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    # Run tests
    short_code = test_create_short_url()
    test_redirect(short_code)
    
    # Wait a moment to simulate some clicks
    print("\nWaiting 2 seconds to simulate clicks...")
    time.sleep(2)
    
    test_statistics(short_code)
    
    print("\nTests completed!")

if __name__ == "__main__":
    main()