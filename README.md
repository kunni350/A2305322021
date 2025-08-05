# Affordmed API Implementation

This project implements both the Registration API and Authorization Token API based on the provided documentation from Afford Medical Technologies.

## Features

- **Registration API**: Python script and web interface (`registration_api.py`, `registration_web.py`)
- **Authorization Token API**: Python script and web interface (`auth_api.py`, `auth_web.py`)
- **Error Handling**: Comprehensive error handling and response validation
- **Security**: Proper handling of sensitive data like clientID, clientSecret, and auth tokens

## Registration API Endpoint

- **URL**: `http://20.244.56.144/evaluation-service/register`
- **Method**: POST
- **Content-Type**: application/json

## Authorization Token API Endpoint

- **URL**: `http://20.244.56.144/evaluation-service/auth`
- **Method**: POST
- **Content-Type**: application/json

## Registration Request Format

```json
{
  "email": "ks11223rd@gmail.com",
  "name": "kunal sharma",
  "mobileNo": "7804996300",
  "githubUsername": "kunni350",
  "rollNo": "ks112",
  "accessCode": "yvhdda"
}
```

## Authorization Token Request Format

```json
{
  "email": "ks11223rd@gmail.com",
  "name": "kunal sharma",
  "rollNo": "A2305322021",
  "accessCode": "yvhdda",
  "clientID": "cd42c6aa-3cf9-41e5-b04a-001b21c88146",
  "clientSecret": "eHQAdzbFUfTVxMPV"
}
```

## Response Format

```json
{
  "email": "user@example.com",
  "name": "user name",
  "rollNo": "roll_number"
}
```

## ⚠️ Important Notes

- **One-time Registration**: You can register only once
- **Save Credentials**: Do not forget to save your clientID and clientSecret
- **No Retrieval**: You cannot retrieve credentials again after registration

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Registration API

#### Option 1: Python Script
```bash
python registration_api.py
```

#### Option 2: Web Interface
```bash
python registration_web.py
```
Then open your browser and navigate to `http://localhost:5000`

### Authorization Token API

#### Option 1: Python Script
```bash
python auth_api.py
```

#### Option 2: Web Interface
```bash
python auth_web.py
```
Then open your browser and navigate to `http://localhost:5001`

## Files

- `registration_api.py` - Registration API command-line script
- `registration_web.py` - Registration API Flask web application
- `auth_api.py` - Authorization Token API command-line script
- `auth_web.py` - Authorization Token API Flask web application
- `requirements.txt` - Python dependencies
- `README.md` - This documentation

## Customization

To use your own registration data, modify the `registration_data` dictionary in `registration_api.py` or use the web interface to input your details.

## Error Handling

The implementation includes comprehensive error handling for:
- Network connectivity issues
- Invalid API responses
- Server errors
- Malformed requests

## Security Considerations

- Never hardcode access codes in production
- Store sensitive credentials securely
- Use HTTPS in production environments
- Validate all input data before sending to API 