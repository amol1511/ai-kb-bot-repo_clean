#!/usr/bin/env python3
"""
🧪 AI Knowledge Base Bot - Test Script
This script tests all components to ensure they work correctly.
"""

import sys
import importlib

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    required_modules = [
        'streamlit',
        'openai',
        'dotenv'
    ]
    
    for module in required_modules:
        try:
            importlib.import_module(module)
            print(f"✅ {module} imported successfully")
        except ImportError as e:
            print(f"❌ Failed to import {module}: {e}")
            return False
    
    return True

def test_app_import():
    """Test if the main app can be imported"""
    print("\n🧪 Testing app import...")
    
    try:
        import app
        print("✅ app.py imported successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to import app.py: {e}")
        return False

def test_streamlit_version():
    """Test Streamlit version"""
    print("\n🧪 Testing Streamlit version...")
    
    try:
        import streamlit as st
        print(f"✅ Streamlit version: {st.__version__}")
        
        # Check if version is compatible
        version_parts = st.__version__.split('.')
        major = int(version_parts[0])
        minor = int(version_parts[1])
        
        if major >= 1 and minor >= 28:
            print("✅ Streamlit version is compatible")
            return True
        else:
            print(f"⚠️  Streamlit version {st.__version__} might be too old")
            return False
            
    except Exception as e:
        print(f"❌ Error checking Streamlit version: {e}")
        return False

def test_python_version():
    """Test Python version"""
    print("\n🧪 Testing Python version...")
    
    version = sys.version_info
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    
    if version >= (3, 8):
        print("✅ Python version is compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor} is too old. Need 3.8+")
        return False

def run_tests():
    """Run all tests"""
    print("🚀 AI Knowledge Base Bot - Component Test")
    print("=" * 50)
    
    tests = [
        test_python_version,
        test_imports,
        test_streamlit_version,
        test_app_import
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your AI bot is ready to deploy.")
        print("\n🚀 To run the application:")
        print("   python deploy.py")
        print("   or double-click run.bat (Windows)")
    else:
        print("❌ Some tests failed. Please fix the issues before deploying.")
        print("\n💡 Common solutions:")
        print("   1. Install Python 3.8+")
        print("   2. Run: pip install -r requirements.txt")
        print("   3. Check internet connection")
    
    return passed == total

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
