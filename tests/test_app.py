#!/usr/bin/env python3
"""
Test script for the Optimised Resource Intelligence Matrix Flask application.
This script tests imports, file structure, and basic functionality.
"""

import sys
import os
import importlib.util

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    
    required_modules = [
        'flask', 'pandas', 'numpy', 'sklearn', 'joblib',
        'plotly', 'pulp', 'matplotlib', 'seaborn'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"[OK] {module}")
        except ImportError as e:
            print(f"[FAIL] {module}: {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\nFailed to import: {', '.join(failed_imports)}")
        return False
    
    print("All imports successful!")
    return True

def test_file_structure():
    """Test if required files and directories exist."""
    print("\nTesting file structure...")
    
    required_paths = [
        'src/flask_app.py',
        'app/',
        'app/templates/',
        'app/static/',
        'app/static/css/',
        'app/static/js/',
        'models/',
        'data/',
        'requirements.txt',
        'README.md'
    ]
    
    missing_paths = []
    
    for path in required_paths:
        if os.path.exists(path):
            print(f"[OK] {path}")
        else:
            print(f"[FAIL] {path}")
            missing_paths.append(path)
    
    if missing_paths:
        print(f"\nMissing paths: {', '.join(missing_paths)}")
        return False
    
    print("File structure is correct!")
    return True

def test_flask_app():
    """Test if Flask app can be created."""
    print("\nTesting Flask app creation...")
    
    try:
        # Add src directory to path
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        
        # Import the Flask app
        from flask_app import app
        
        # Test app creation
        with app.test_client() as client:
            print("[OK] Flask app created successfully")
            return True
            
    except Exception as e:
        print(f"[FAIL] Flask app creation failed: {e}")
        return False

def test_models():
    """Test if model files exist."""
    print("\nTesting model files...")
    
    model_files = [
        'models/resource_classifier.pkl',
        'models/performance_regressor.pkl',
        'models/enrollment_predictor.pkl',
        'models/cluster_model.pkl',
        'models/feature_scaler.pkl',
        'models/future_scaler.pkl',
        'models/cluster_scaler.pkl',
        'models/province_encoder.pkl',
        'models/location_encoder.pkl',
        'models/school_type_encoder.pkl',
        'models/infrastructure_encoder.pkl',
        'models/resources_encoder.pkl',
        'models/performance_encoder.pkl',
        'models/feature_columns.pkl',
        'models/future_features.pkl',
        'models/cluster_features.pkl'
    ]
    
    missing_models = []
    
    for model_file in model_files:
        if os.path.exists(model_file):
            print(f"[OK] {model_file}")
        else:
            print(f"[FAIL] {model_file}")
            missing_models.append(model_file)
    
    if missing_models:
        print(f"\nMissing model files: {len(missing_models)}")
        print("Run 'python save_models.py' to generate them")
        return False
    
    print("All model files exist!")
    return True

def test_data():
    """Test if data files exist."""
    print("\nTesting data files...")
    
    data_files = [
        'data/processed_dataset.csv'
    ]
    
    missing_data = []
    
    for data_file in data_files:
        if os.path.exists(data_file):
            print(f"[OK] {data_file}")
        else:
            print(f"[FAIL] {data_file}")
            missing_data.append(data_file)
    
    if missing_data:
        print(f"\nMissing data files: {', '.join(missing_data)}")
        print("Run 'python generate_education_dataset.py' and 'python save_models.py' to generate them")
        return False
    
    print("All data files exist!")
    return True

def main():
    """Main test function."""
    print("Optimised Resource Intelligence Matrix - Test Suite")
    print("=" * 60)
    
    tests = [
        ("Import Test", test_imports),
        ("File Structure Test", test_file_structure),
        ("Flask App Test", test_flask_app),
        ("Model Files Test", test_models),
        ("Data Files Test", test_data)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{test_name}")
        print("-" * len(test_name))
        
        try:
            if test_func():
                passed += 1
                print(f"[PASS] {test_name}")
            else:
                print(f"[FAIL] {test_name}")
        except Exception as e:
            print(f"[ERROR] {test_name}: {e}")
    
    print("\n" + "=" * 60)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("All tests passed! The application is ready to run.")
        print("Run 'python flask_app.py' to start the application.")
    else:
        print("Some tests failed. Please fix the issues before running the application.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
