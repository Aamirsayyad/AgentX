#!/usr/bin/env python3
"""
Setup Verification Script
Run this to verify your installation is correct
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.10+"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python version: {version.major}.{version.minor}.{version.micro} (Need 3.10+)")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit',
        'crewai',
        'langchain',
        'langchain_google_genai',
        'google.generativeai',
        'pypdf',
        'pdfplumber',
        'docx',
        'pandas',
        'plotly',
        'dotenv'
    ]
    
    missing = []
    installed = []
    
    for package in required_packages:
        try:
            if package == 'docx':
                __import__('docx')
            elif package == 'dotenv':
                __import__('dotenv')
            else:
                __import__(package)
            installed.append(package)
        except ImportError:
            missing.append(package)
    
    print(f"\n📦 Package Check:")
    for pkg in installed:
        print(f"  ✅ {pkg}")
    
    if missing:
        print(f"\n❌ Missing packages:")
        for pkg in missing:
            print(f"  ❌ {pkg}")
        return False
    
    return True

def check_env_file():
    """Check if .env file exists and has API key"""
    env_path = Path('.env')
    
    if not env_path.exists():
        print("\n❌ .env file not found")
        print("   Create it from .env.example and add your GOOGLE_API_KEY")
        return False
    
    print("\n✅ .env file exists")
    
    # Check if API key is set
    with open(env_path, 'r') as f:
        content = f.read()
        if 'GOOGLE_API_KEY=' in content and 'your-google-api-key' not in content:
            # Check if it's not empty
            for line in content.split('\n'):
                if line.startswith('GOOGLE_API_KEY='):
                    key = line.split('=', 1)[1].strip()
                    if key and key != 'your-google-api-key-here':
                        print("✅ GOOGLE_API_KEY is set")
                        return True
    
    print("⚠️  GOOGLE_API_KEY not configured in .env")
    return False

def check_project_files():
    """Check if all required project files exist"""
    required_files = [
        'app.py',
        'agents.py',
        'resume_parser.py',
        'requirements.txt',
        '.env.example',
        'README.md'
    ]
    
    print("\n📁 Project Files:")
    all_exist = True
    
    for file in required_files:
        if Path(file).exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file}")
            all_exist = False
    
    return all_exist

def main():
    print("="*60)
    print("🔍 AI Resume Screening System - Setup Verification")
    print("="*60)
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Environment File": check_env_file(),
        "Project Files": check_project_files()
    }
    
    print("\n" + "="*60)
    print("📊 Verification Summary")
    print("="*60)
    
    for check_name, result in checks.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name}: {status}")
    
    all_passed = all(checks.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 All checks passed! You're ready to run the application.")
        print("\nNext steps:")
        print("  1. Run: streamlit run app.py")
        print("  2. Or use: run.bat (Windows) or ./run.sh (Mac/Linux)")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Create .env file: copy .env.example .env")
        print("  - Add your Google Gemini API key to .env file")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
