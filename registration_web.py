from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

class RegistrationAPI:
    def __init__(self):
        self.base_url = "https://20.244.56.144/evaluation-service"
        self.register_endpoint = f"{self.base_url}/register"
    
    def register_user(self, email, name, mobile_no, github_username, roll_no, access_code):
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

api = RegistrationAPI()

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Registration API</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f5f5f5;
            }
            .container {
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #333;
                text-align: center;
                margin-bottom: 30px;
            }
            .form-group {
                margin-bottom: 20px;
            }
            label {
                display: block;
                margin-bottom: 5px;
                font-weight: bold;
                color: #555;
            }
            input[type="text"], input[type="email"] {
                width: 100%;
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 5px;
                font-size: 16px;
                box-sizing: border-box;
            }
            button {
                background-color: #007bff;
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                width: 100%;
            }
            button:hover {
                background-color: #0056b3;
            }
            .warning {
                background-color: #fff3cd;
                border: 1px solid #ffeaa7;
                color: #856404;
                padding: 15px;
                border-radius: 5px;
                margin-bottom: 20px;
            }
            .result {
                margin-top: 20px;
                padding: 15px;
                border-radius: 5px;
            }
            .success {
                background-color: #d4edda;
                border: 1px solid #c3e6cb;
                color: #155724;
            }
            .error {
                background-color: #f8d7da;
                border: 1px solid #f5c6cb;
                color: #721c24;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Registration API</h1>
            
            <div class="warning">
                <strong>⚠️ Important:</strong> You can register only once. Do not forget to save your clientID and clientSecret; you cannot retrieve them again.
            </div>
            
            <form id="registrationForm">
                <div class="form-group">
                    <label for="email">Email:</label>
                    <input type="email" id="email" name="email" value="ks11223rd@gmail.com" required>
                </div>
                
                <div class="form-group">
                    <label for="name">Name:</label>
                    <input type="text" id="name" name="name" value="kunal sharma" required>
                </div>
                
                <div class="form-group">
                    <label for="mobileNo">Mobile Number:</label>
                    <input type="text" id="mobileNo" name="mobileNo" value="7804996300" required>
                </div>
                
                <div class="form-group">
                    <label for="githubUsername">GitHub Username:</label>
                    <input type="text" id="githubUsername" name="githubUsername" value="kunni350" required>
                </div>
                
                <div class="form-group">
                    <label for="rollNo">Roll Number:</label>
                    <input type="text" id="rollNo" name="rollNo" value="ks112" required>
                </div>
                
                <div class="form-group">
                    <label for="accessCode">Access Code:</label>
                    <input type="text" id="accessCode" name="accessCode" value="yvhdda" required>
                </div>
                
                <button type="submit">Register</button>
            </form>
            
            <div id="result"></div>
        </div>
        
        <script>
            document.getElementById('registrationForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = new FormData(this);
                const data = Object.fromEntries(formData);
                
                try {
                    const response = await fetch('/register', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify(data)
                    });
                    
                    const result = await response.json();
                    const resultDiv = document.getElementById('result');
                    
                    if (result.success) {
                        resultDiv.className = 'result success';
                        resultDiv.innerHTML = `
                            <h3>✅ Registration Successful!</h3>
                            <p><strong>Response:</strong></p>
                            <pre>${JSON.stringify(result.data, null, 2)}</pre>
                            <p><strong>⚠️ Remember to save your clientID and clientSecret!</strong></p>
                        `;
                    } else {
                        resultDiv.className = 'result error';
                        resultDiv.innerHTML = `
                            <h3>❌ Registration Failed!</h3>
                            <p><strong>Error:</strong> ${result.error}</p>
                        `;
                    }
                } catch (error) {
                    const resultDiv = document.getElementById('result');
                    resultDiv.className = 'result error';
                    resultDiv.innerHTML = `
                        <h3>❌ Error!</h3>
                        <p>${error.message}</p>
                    `;
                }
            });
        </script>
    </body>
    </html>
    '''

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    
    result = api.register_user(
        email=data['email'],
        name=data['name'],
        mobile_no=data['mobileNo'],
        github_username=data['githubUsername'],
        roll_no=data['rollNo'],
        access_code=data['accessCode']
    )
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)