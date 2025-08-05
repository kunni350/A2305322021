import requests
import json

def test_direct_auth():
    """Test authentication with exact format from successful response"""
    
    # Test with your actual credentials
    auth_data = {
        "email": "ks11223rd@gmail.com",
        "name": "kunal sharma",
        "rollNo": "aa1bb",  # Try the original roll number from registration
        "accessCode": "yvhdda",
        "clientID": "cd42c6aa-3cf9-41e5-b04a-001b21c88146",
        "clientSecret": "eHQAdzbFUfTVxMPV"
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    endpoint = "http://20.244.56.144/evaluation-service/auth"
    
    print("Testing direct authentication...")
    print(f"Endpoint: {endpoint}")
    print(f"Data: {json.dumps(auth_data, indent=2)}")
    print("=" * 50)
    
    try:
        response = requests.post(endpoint, json=auth_data, headers=headers)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code in [200, 201]:
            result = response.json()
            print("\n✅ SUCCESS! Authentication successful!")
            print(f"Token Type: {result.get('token_type', 'Not found')}")
            print(f"Access Token: {result.get('access_token', 'Not found')[:50]}...")
            print(f"Expires In: {result.get('expires_in', 'Not found')}")
            return result
        else:
            print(f"\n❌ Authentication failed with status {response.status_code}")
            return None
            
    except Exception as e:
        print(f"Error: {e}")
        return None

if __name__ == "__main__":
    result = test_direct_auth() 