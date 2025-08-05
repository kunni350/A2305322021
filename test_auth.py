import requests
import json

def test_auth_endpoints():
    """Test different authentication endpoint variations"""
    
    # Your authentication data
    auth_data = {
        "email": "ks11223rd@gmail.com",
        "name": "kunal sharma",
        "rollNo": "A2305322021",
        "accessCode": "yvhdda",
        "clientID": "cd42c6aa-3cf9-41e5-b04a-001b21c88146",
        "clientSecret": "eHQAdzbFUfTVxMPV"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    # Test different endpoint variations
    endpoints = [
        "http://20.244.56.144/evaluation-service/auth",
        "http://20.244.56.144/evaluation-service/authenticate",
        "http://20.244.56.144/evaluation-service/token",
        "http://20.244.56.144/evaluation-service/login"
    ]
    
    print("Testing authentication endpoints...")
    print("=" * 50)
    
    for endpoint in endpoints:
        try:
            print(f"\nTesting endpoint: {endpoint}")
            response = requests.post(endpoint, json=auth_data, headers=headers)
            print(f"Status Code: {response.status_code}")
            print(f"Response: {response.text[:200]}...")
            
            if response.status_code == 200:
                print("✅ SUCCESS! Found working endpoint!")
                return response.json()
                
        except Exception as e:
            print(f"Error: {e}")
    
    print("\n❌ No working endpoint found.")
    return None

if __name__ == "__main__":
    result = test_auth_endpoints()
    if result:
        print(f"\n✅ Authentication successful!")
        print(f"Token: {result.get('access_token', 'Not found')}")
        print(f"Token Type: {result.get('token_type', 'Not found')}")
        print(f"Expires In: {result.get('expires_in', 'Not found')}") 