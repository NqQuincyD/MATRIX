#!/usr/bin/env python3
"""
Main entry point for the Optimised Resource Intelligence Matrix Flask application.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from flask_app import app

if __name__ == '__main__':
    print("Starting Optimised Resource Intelligence Matrix...")
    print("Application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\nApplication stopped by user")
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)
