from flask import Flask, request, jsonify, redirect
from flask_cors import CORS
import string
import random
import time
import json
from datetime import datetime, timedelta
import os
from logging_middleware import Log

app = Flask(__name__)
CORS(app)

# In-memory storage for URLs (in production, use a database)
url_storage = {}
# In-memory storage for click statistics
click_stats = {}

def generate_short_code(length=6):
    """Generate a random alphanumeric short code"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def is_valid_url(url):
    """Basic URL validation"""
    # This is a simple check - in production, use a more robust validation
    return url.startswith('http://') or url.startswith('https://')

def is_valid_short_code(code):
    """Validate short code format"""
    return code and len(code) >= 3 and len(code) <= 10 and all(c in string.ascii_letters + string.digits for c in code)

@app.route('/shorturl', methods=['POST'])
def create_short_url():
    """Create a new shortened URL"""
    Log("backend", "info", "api", "Received request to create short URL")
    
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            Log("backend", "error", "api", "Missing URL in request")
            return jsonify({
                "error": "Missing URL"
            }), 400
        
        original_url = data['url']
        validity_minutes = data.get('validity', 30)  # Default 30 minutes
        custom_short_code = data.get('shortcode', None)
        
        # Validate URL
        if not is_valid_url(original_url):
            Log("backend", "error", "api", f"Invalid URL format: {original_url}")
            return jsonify({
                "error": "Invalid URL format"
            }), 400
        
        # Validate validity period
        if not isinstance(validity_minutes, int) or validity_minutes < 1 or validity_minutes > 1440:
            Log("backend", "error", "api", f"Invalid validity period: {validity_minutes}")
            return jsonify({
                "error": "Validity must be between 1 and 1440 minutes"
            }), 400
        
        # Handle custom short code
        if custom_short_code:
            if not is_valid_short_code(custom_short_code):
                Log("backend", "error", "api", f"Invalid short code format: {custom_short_code}")
                return jsonify({
                    "error": "Short code must be 3-10 alphanumeric characters"
                }), 400
            
            if custom_short_code in url_storage:
                Log("backend", "error", "api", f"Short code already exists: {custom_short_code}")
                return jsonify({
                    "error": "Short code already in use"
                }), 409
            
            short_code = custom_short_code
        else:
            # Generate a unique short code
            while True:
                short_code = generate_short_code()
                if short_code not in url_storage:
                    break
        
        # Calculate expiry time
        expiry_time = datetime.now() + timedelta(minutes=validity_minutes)
        expiry_iso = expiry_time.isoformat()
        
        # Store the URL data
        url_storage[short_code] = {
            "original_url": original_url,
            "created_at": datetime.now().isoformat(),
            "expiry": expiry_iso,
            "validity_minutes": validity_minutes
        }
        
        # Initialize click statistics
        click_stats[short_code] = []
        
        Log("backend", "info", "api", f"Created short URL with code: {short_code}")
        
        # Return the shortened URL info
        return jsonify({
            "shortLink": f"http://{request.host}/{short_code}",
            "expiry": expiry_iso
        }), 201
        
    except Exception as e:
        Log("backend", "error", "api", f"Error creating short URL: {str(e)}")
        return jsonify({
            "error": "Internal server error"
        }), 500

@app.route('/<short_code>', methods=['GET'])
def redirect_to_original(short_code):
    """Redirect to the original URL"""
    Log("backend", "info", "api", f"Redirect request for short code: {short_code}")
    
    # Check if short code exists
    if short_code not in url_storage:
        Log("backend", "error", "api", f"Short code not found: {short_code}")
        return jsonify({
            "error": "Short URL not found"
        }), 404
    
    url_data = url_storage[short_code]
    
    # Check if URL has expired
    if datetime.now() > datetime.fromisoformat(url_data['expiry']):
        Log("backend", "warn", "api", f"Expired short URL accessed: {short_code}")
        return jsonify({
            "error": "This shortened URL has expired"
        }), 410
    
    # Record click statistics
    click_info = {
        "timestamp": datetime.now().isoformat(),
        "referrer": request.referrer or "direct",
        "user_agent": request.user_agent.string,
        "ip": request.remote_addr
    }
    
    click_stats[short_code].append(click_info)
    Log("backend", "info", "api", f"Redirecting {short_code} to {url_data['original_url']}")
    
    # Redirect to the original URL
    return redirect(url_data['original_url'])

@app.route('/shorturl/<short_code>/stats', methods=['GET'])
def get_url_statistics(short_code):
    """Get statistics for a specific shortened URL"""
    Log("backend", "info", "api", f"Statistics requested for short code: {short_code}")
    
    # Check if short code exists
    if short_code not in url_storage:
        Log("backend", "error", "api", f"Short code not found for stats: {short_code}")
        return jsonify({
            "error": "Short URL not found"
        }), 404
    
    url_data = url_storage[short_code]
    clicks = click_stats.get(short_code, [])
    
    # Prepare statistics response
    stats = {
        "originalUrl": url_data["original_url"],
        "shortCode": short_code,
        "created": url_data["created_at"],
        "expiry": url_data["expiry"],
        "totalClicks": len(clicks),
        "clickDetails": clicks
    }
    
    Log("backend", "info", "api", f"Returning statistics for {short_code} with {len(clicks)} clicks")
    return jsonify(stats)

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    Log("backend", "info", "server", f"Starting URL shortener backend on port {port}")
    app.run(host='0.0.0.0', port=port, debug=True)