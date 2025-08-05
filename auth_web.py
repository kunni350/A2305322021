from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

class AuthAPI:
    def __init__(self):
        self.base_url = "https://20.244.56.144/evaluation-service"
        self.auth_endpoint = f"{self.base_url}/auth"
    
    def get_auth_token(self, email, name, roll_no, access_code, client_id, client_secret):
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

api = AuthAPI()

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Authorization Token API</title>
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
                background-color: #28a745;
                color: white;
                padding: 12px 30px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                font-size: 16px;
                width: 100%;
            }
            button:hover {
                background-color: #218838;
            }
            .info {
                background-color: #d1ecf1;
                border: 1px solid #bee5eb;
                color: #0c5460;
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
            <h1>Authorization Token API</h1>
            
            <div class="info">
                <strong>ℹ️ Information:</strong> After successful registration, you must obtain an Authorization Token to access the Test Server APIs.
            </div>
            
            <form id="authForm">
                <div class="form-group">
                    <label for="email">Email:</label>
                    <input type="email" id="email" name="email" value="ks11223rd@gmail.com" required>
                </div>
                
                <div class="form-group">
                    <label for="name">Name:</label>
                    <input type="text" id="name" name="name" value="kunal sharma" required>
                </div>
                
                <div class="form-group">
                    <label for="rollNo">Roll Number:</label>
                    <input type="text" id="rollNo" name="rollNo" value="aa1bb" required>
                </div>
                
                <div class="form-group">
                    <label for="accessCode">Access Code:</label>
                    <input type="text" id="accessCode" name="accessCode" value="yvhdda" required>
                </div>
                
                <div class="form-group">
                    <label for="clientID">Client ID:</label>
                    <input type="text" id="clientID" name="clientID" value="cd42c6aa-3cf9-41e5-b04a-001b21c88146" required>
                </div>
                
                <div class="form-group">
                    <label for="clientSecret">Client Secret:</label>
                    <input type="text" id="clientSecret" name="clientSecret" value="eHQAdzbFUfTVxMPV" required>
                </div>
                
                <button type="submit">Get Authorization Token</button>
            </form>
            
            <div id="result"></div>
        </div>
        
        <script>
            document.getElementById('authForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = new FormData(this);
                const data = Object.fromEntries(formData);
                
                try {
                    const response = await fetch('/auth', {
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
                            <h3>✅ Authentication Successful!</h3>
                            <p><strong>Response:</strong></p>
                            <pre>${JSON.stringify(result.data, null, 2)}</pre>
                            <p><strong>🔑 Save your authorization token for future API calls!</strong></p>
                        `;
                    } else {
                        resultDiv.className = 'result error';
                        resultDiv.innerHTML = `
                            <h3>❌ Authentication Failed!</h3>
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

@app.route('/auth', methods=['POST'])
def auth():
    data = request.json
    
    result = api.get_auth_token(
        email=data['email'],
        name=data['name'],
        roll_no=data['rollNo'],
        access_code=data['accessCode'],
        client_id=data['clientID'],
        client_secret=data['clientSecret']
    )
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)