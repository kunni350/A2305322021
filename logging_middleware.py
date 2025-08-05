import requests
import json
from datetime import datetime
from typing import Literal

class LoggingMiddleware:
    """
    Reusable Logging Middleware that makes API calls to the Test Server
    """
    
    def __init__(self, test_server_url: str = "https://20.244.56.144/evaluation-service", auth_token: str = None):
        self.test_server_url = test_server_url
        self.log_endpoint = f"{test_server_url}/logs"
        self.auth_token = auth_token
    
    def log(self, stack: str, level: str, package: str, message: str) -> dict:
        """
        Log function that makes an API call to the Test Server
        
        Args:
            stack (str): The stack where the log is coming from ("backend", "frontend")
            level (str): Log level ("debug", "info", "warn", "error", "fatal")
            package (str): The package/module where the log is generated
            message (str): Descriptive message about what's happening
            
        Returns:
            dict: Response from the Test Server
        """
        payload = {
            "stack": stack,
            "level": level,
            "package": package,
            "message": message
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        if self.auth_token:
            headers["Authorization"] = f"Bearer {self.auth_token}"
        
        # Always log locally first
        self._log_locally(stack, level, package, message)
        
        try:
            response = requests.post(
                self.log_endpoint,
                json=payload,
                headers=headers
            )
            
            if response.status_code in [200, 201]:
                return {
                    "success": True,
                    "data": response.json() if response.text else {},
                    "message": "Log sent successfully"
                }
            else:
                return {
                    "success": False,
                    "error": f"Log failed with status code: {response.status_code}",
                    "response": response.text,
                    "local_log": True
                }
                
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}",
                "local_log": True
            }
    
    def _log_locally(self, stack: str, level: str, package: str, message: str):
        """Log message locally as fallback"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {level.upper()} [{stack}/{package}] {message}"
        print(log_entry)

# Global logging instance
logger = LoggingMiddleware()

def Log(stack: str, level: str, package: str, message: str) -> dict:
    """
    Global Log function that can be imported and used throughout the codebase
    
    Args:
        stack (str): The stack where the log is coming from
        level (str): Log level (error, fatal, info, warning, debug)
        package (str): The package/module where the log is generated
        message (str): Descriptive message about what's happening
        
    Returns:
        dict: Response from the Test Server
    """
    return logger.log(stack, level, package, message)

# Example usage functions
def log_error(stack: str, package: str, message: str) -> dict:
    """Helper function for logging errors"""
    return Log(stack, "error", package, message)

def log_fatal(stack: str, package: str, message: str) -> dict:
    """Helper function for logging fatal errors"""
    return Log(stack, "fatal", package, message)

def log_info(stack: str, package: str, message: str) -> dict:
    """Helper function for logging info messages"""
    return Log(stack, "info", package, message)

def log_warn(stack: str, package: str, message: str) -> dict:
    """Helper function for logging warnings"""
    return Log(stack, "warn", package, message)

def log_debug(stack: str, package: str, message: str) -> dict:
    """Helper function for logging debug messages"""
    return Log(stack, "debug", package, message)