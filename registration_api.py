import requests
import json
from logging_middleware import Log

class RegistrationAPI:
    def __init__(self):
        self.base_url = "https://20.244.56.144/evaluation-service"
        self.register_endpoint = f"{self.base_url}/register"
    
    def register_user(self, email, name, mobile_no, github_username, roll_no, access_code):
        """
        Register a user using the provided API endpoint
        
        Args:
            email (str): User's email address
            name (str): User's full name
            mobile_no (str): User's mobile number
            github_username (str): User's GitHub username
            roll_no (str): User's roll number
            access_code (str): Access code for registration
            
        Returns:
            dict: Response from the API
        """
        payload = {
            "email": email,
            "name": name,
            "mobileNo": mobile_no,
            "githubUsername": github_username,
            "rollNo": roll_no,
            "accessCode": access_code
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(
                self.register_endpoint,
                json=payload,
                headers=headers
            )
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "data": response.json(),
                    "message": "Registration successful"
                }
            else:
                return {
                    "success": False,
                    "error": f"Registration failed with status code: {response.status_code}",
                    "response": response.text
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}"
            }

def main():
    # Example usage
    api = RegistrationAPI()
    
    # Registration data
    registration_data = {
        "email": "ks11223rd@gmail.com",
        "name": "kunal sharma",
        "mobile_no": "7804996300",
        "github_username": "kunni350",
        "roll_no": "A2305322021",
        "access_code": "yvhdda"
    }
    
    print("Attempting to register user...")
    Log("backend", "info", "registration", "User registration attempt initiated")
    result = api.register_user(**registration_data)
    
    if result["success"]:
        print("✅ Registration successful!")
        print("Response data:", json.dumps(result["data"], indent=2))
        print("\n⚠️  IMPORTANT: Save your clientID and clientSecret if provided in the response!")
        print("You can register only once and cannot retrieve them again.")
        Log("backend", "info", "registration", "User registration completed successfully")
    else:
        print("❌ Registration failed!")
        print("Error:", result["error"])
        Log("backend", "error", "registration", f"Registration failed: {result['error']}")

if __name__ == "__main__":
    main()