#!/usr/bin/env python3
"""
Run script for the Optimised Resource Intelligence Matrix Flask application.
This script checks requirements and starts the Flask application.
"""

import sys
import os
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("Error: Python 3.8 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    return True

def check_requirements():
    """Check if required packages are installed."""
    required_packages = [
        'flask', 'pandas', 'numpy', 'scikit-learn', 'joblib',
        'plotly', 'pulp', 'matplotlib', 'seaborn'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("Error: The following required packages are missing:")
        for package in missing_packages:
            print(f"  - {package}")
        print("\nPlease install them using:")
        print("pip install -r requirements.txt")
        return False
    
    return True

def check_files():
    """Check if required files exist."""
    required_files = [
        'flask_app.py',
        'models/resource_classifier.pkl',
        'models/performance_regressor.pkl',
        'models/enrollment_predictor.pkl',
        'models/cluster_model.pkl',
        'data/processed_dataset.csv'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("Error: The following required files are missing:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        print("\nPlease run the following commands to generate them:")
        print("python generate_education_dataset.py")
        print("python save_models.py")
        return False
    
    return True

def main():
    """Main function to run the application."""
    print("Optimised Resource Intelligence Matrix")
    print("=" * 50)
    
    # Check Python version
    print("Checking Python version...")
    if not check_python_version():
        sys.exit(1)
    print("✓ Python version is compatible")
    
    # Check required packages
    print("Checking required packages...")
    if not check_requirements():
        sys.exit(1)
    print("✓ All required packages are installed")
    
    # Check required files
    print("Checking required files...")
    if not check_files():
        sys.exit(1)
    print("✓ All required files exist")
    
    print("\nStarting Flask application...")
    print("The application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        # Import and run the Flask app
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from flask_app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\nApplication stopped by user")
    except Exception as e:
        print(f"Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
