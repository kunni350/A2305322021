/**
 * Reusable Logging Middleware that makes API calls to the Test Server
 */
class LoggingMiddleware {
  constructor(testServerUrl = "https://20.244.56.144/evaluation-service", authToken = null) {
    this.testServerUrl = testServerUrl;
    this.logEndpoint = `${testServerUrl}/logs`;
    this.authToken = authToken;
  }

  /**
   * Log function that makes an API call to the Test Server
   * 
   * @param {string} stack - The stack where the log is coming from ("backend", "frontend")
   * @param {string} level - Log level ("debug", "info", "warn", "error", "fatal")
   * @param {string} packageName - The package/module where the log is generated
   * @param {string} message - Descriptive message about what's happening
   * @returns {Promise<object>} - Response from the Test Server
   */
  async log(stack, level, packageName, message) {
    const payload = {
      stack,
      level,
      package: packageName,
      message
    };

    const headers = {
      "Content-Type": "application/json"
    };

    if (this.authToken) {
      headers["Authorization"] = `Bearer ${this.authToken}`;
    }

    // Always log locally first
    this._logLocally(stack, level, packageName, message);

    try {
      const response = await fetch(this.logEndpoint, {
        method: 'POST',
        headers: headers,
        body: JSON.stringify(payload)
      });

      if (response.ok) {
        const data = await response.json().catch(() => ({}));
        return {
          success: true,
          data: data,
          message: "Log sent successfully"
        };
      } else {
        return {
          success: false,
          error: `Log failed with status code: ${response.status}`,
          response: await response.text(),
          localLog: true
        };
      }
    } catch (e) {
      return {
        success: false,
        error: `Request failed: ${e.message}`,
        localLog: true
      };
    }
  }

  /**
   * Log message locally as fallback
   * 
   * @param {string} stack - The stack where the log is coming from
   * @param {string} level - Log level
   * @param {string} packageName - The package/module where the log is generated
   * @param {string} message - Descriptive message about what's happening
   */
  _logLocally(stack, level, packageName, message) {
    const timestamp = new Date().toISOString().replace('T', ' ').substring(0, 19);
    const logEntry = `[${timestamp}] ${level.toUpperCase()} [${stack}/${packageName}] ${message}`;
    console.log(logEntry);
  }
}

// Global logging instance
const logger = new LoggingMiddleware();

/**
 * Global Log function that can be imported and used throughout the codebase
 * 
 * @param {string} stack - The stack where the log is coming from
 * @param {string} level - Log level (error, fatal, info, warning, debug)
 * @param {string} packageName - The package/module where the log is generated
 * @param {string} message - Descriptive message about what's happening
 * @returns {Promise<object>} - Response from the Test Server
 */
export function Log(stack, level, packageName, message) {
  return logger.log(stack, level, packageName, message);
}

// Helper functions
export function logError(stack, packageName, message) {
  return Log(stack, "error", packageName, message);
}

export function logInfo(stack, packageName, message) {
  return Log(stack, "info", packageName, message);
}

export function logDebug(stack, packageName, message) {
  return Log(stack, "debug", packageName, message);
}

export function logWarn(stack, packageName, message) {
  return Log(stack, "warn", packageName, message);
}

export function logFatal(stack, packageName, message) {
  return Log(stack, "fatal", packageName, message);
}