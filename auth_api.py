import requests
import json
from logging_middleware import Log

class AuthAPI:
    def __init__(self):
        self.base_url = "https://20.244.56.144/evaluation-service"
        self.auth_endpoint = f"{self.base_url}/auth"
    
    def get_auth_token(self, email, name, roll_no, access_code, client_id, client_secret):
        """
        Get authorization token using the provided API endpoint
        
        Args:
            email (str): User's email address
            name (str): User's full name
            roll_no (str): User's roll number
            access_code (str): Access code for authentication
            client_id (str): Client ID from registration
            client_secret (str): Client Secret from registration
            
        Returns:
            dict: Response from the API
        """
        payload = {
            "email": email,
            "name": name,
            "rollNo": roll_no,
            "accessCode": access_code,
            "clientID": client_id,
            "clientSecret": client_secret
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(
                self.auth_endpoint,
                json=payload,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Authentication successful"
                }
            else:
                return {
                    "success": False,
                    "error": f"Authentication failed with status code: {response.status_code}",
                    "response": response.text
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}"
            }

def main():
    # Authentication data
    auth_data = {
        "email": "ks11223rd@gmail.com",
        "name": "kunal sharma",
        "roll_no": "aa1bb",
        "access_code": "yvhdda",
        "client_id": "cd42c6aa-3cf9-41e5-b04a-001b21c88146",
        "client_secret": "eHQAdzbFUfTVxMPV"
    }
    
    print("Attempting to get authorization token...")
    Log("backend", "info", "auth", "Authentication attempt initiated")
    api = AuthAPI()
    result = api.get_auth_token(**auth_data)
    
    if result["success"]:
        print("✅ Authentication successful!")
        print("Response data:", json.dumps(result["data"], indent=2))
        print("\n🔑 Save your authorization token for future API calls!")
        Log("backend", "info", "auth", "Authentication completed successfully")
    else:
        print("❌ Authentication failed!")
        print("Error:", result["error"])
        Log("backend", "error", "auth", f"Authentication failed: {result['error']}")

if __name__ == "__main__":
    main()