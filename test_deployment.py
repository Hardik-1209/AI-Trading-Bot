#!/usr/bin/env python3
"""
Deployment Test Script for Trading Bot
Tests if all required files and configurations are ready for Render deployment.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

def print_status(message, status="INFO"):
    """Print status message with color coding"""
    colors = {
        "INFO": "\033[94m",    # Blue
        "SUCCESS": "\033[92m", # Green
        "WARNING": "\033[93m", # Yellow
        "ERROR": "\033[91m",   # Red
        "RESET": "\033[0m"     # Reset
    }
    print(f"{colors.get(status, '')}[{status}]{colors['RESET']} {message}")

def check_file_exists(file_path, required=True):
    """Check if a file exists"""
    exists = os.path.exists(file_path)
    if exists:
        print_status(f"✅ {file_path} - Found", "SUCCESS")
    elif required:
        print_status(f"❌ {file_path} - Missing (Required)", "ERROR")
    else:
        print_status(f"⚠️ {file_path} - Missing (Optional)", "WARNING")
    return exists

def check_directory_structure():
    """Check if the directory structure is correct"""
    print_status("Checking directory structure...", "INFO")
    
    required_dirs = [
        "backend",
        "backend/models",
        "backend/routes",
        "frontend",
        "frontend/src",
        "frontend/src/components"
    ]
    
    all_good = True
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print_status(f"✅ {dir_path}/ - Found", "SUCCESS")
        else:
            print_status(f"❌ {dir_path}/ - Missing", "ERROR")
            all_good = False
    
    return all_good

def check_required_files():
    """Check if all required files exist"""
    print_status("Checking required files...", "INFO")
    
    required_files = [
        "render.yaml",
        "Dockerfile",
        "requirements-ultra-minimal.txt",
        "backend/app.py",
        "backend/models/paper_trade.py",
        "backend/auto_trader.py",
        "frontend/package.json",
        "frontend/src/App.js",
        "frontend/src/components/TradeBot.js"
    ]
    
    optional_files = [
        "README.md",
        "render-deploy.sh",
        "RENDER_DEPLOYMENT.md",
        ".gitignore"
    ]
    
    all_good = True
    
    # Check required files
    for file_path in required_files:
        if not check_file_exists(file_path, required=True):
            all_good = False
    
    # Check optional files
    for file_path in optional_files:
        check_file_exists(file_path, required=False)
    
    return all_good

def check_python_dependencies():
    """Check if Python dependencies are properly configured"""
    print_status("Checking Python dependencies...", "INFO")
    
    if not check_file_exists("requirements-ultra-minimal.txt"):
        return False
    
    try:
        with open("requirements-ultra-minimal.txt", "r") as f:
            requirements = f.read()
        
        required_packages = [
            "flask",
            "flask-cors",
            "ccxt",
            "pandas",
            "numpy",
            "ta",
            "groq",
            "python-dotenv"
        ]
        
        missing_packages = []
        for package in required_packages:
            if package not in requirements:
                missing_packages.append(package)
        
        if missing_packages:
            print_status(f"❌ Missing packages in requirements-ultra-minimal.txt: {', '.join(missing_packages)}", "ERROR")
            return False
        else:
            print_status("✅ All required Python packages found in requirements-ultra-minimal.txt", "SUCCESS")
            return True
            
    except Exception as e:
        print_status(f"❌ Error reading requirements-ultra-minimal.txt: {e}", "ERROR")
        return False

def check_render_config():
    """Check if render.yaml is properly configured"""
    print_status("Checking Render configuration...", "INFO")
    
    if not check_file_exists("render.yaml"):
        return False
    
    try:
        with open("render.yaml", "r") as f:
            config = f.read()
        
        required_configs = [
            "type: web",
            "env: docker",
            "dockerfilePath: ./Dockerfile",
            "GROQ_API_KEY"
        ]
        
        missing_configs = []
        for config_item in required_configs:
            if config_item not in config:
                missing_configs.append(config_item)
        
        if missing_configs:
            print_status(f"❌ Missing configurations in render.yaml: {', '.join(missing_configs)}", "ERROR")
            return False
        else:
            print_status("✅ Render configuration looks good", "SUCCESS")
            return True
            
    except Exception as e:
        print_status(f"❌ Error reading render.yaml: {e}", "ERROR")
        return False

def check_flask_app():
    """Check if Flask app is properly configured"""
    print_status("Checking Flask application...", "INFO")
    
    if not check_file_exists("backend/app.py"):
        return False
    
    try:
        with open("backend/app.py", "r") as f:
            app_code = f.read()
        
        required_components = [
            "from flask import Flask",
            "app = Flask(__name__)",
            "CORS(app)",
            "if __name__ == '__main__':",
            "app.run"
        ]
        
        missing_components = []
        for component in required_components:
            if component not in app_code:
                missing_components.append(component)
        
        if missing_components:
            print_status(f"❌ Missing components in app.py: {', '.join(missing_components)}", "ERROR")
            return False
        else:
            print_status("✅ Flask application looks good", "SUCCESS")
            return True
            
    except Exception as e:
        print_status(f"❌ Error reading app.py: {e}", "ERROR")
        return False

def check_environment_variables():
    """Check if environment variables are properly configured"""
    print_status("Checking environment variables...", "INFO")
    
    # Check if .env file exists (optional)
    if check_file_exists(".env", required=False):
        print_status("✅ .env file found (for local development)", "SUCCESS")
    
    # Check if environment variables are mentioned in code
    try:
        with open("backend/app.py", "r") as f:
            app_code = f.read()
        
        if "os.getenv('GROQ_API_KEY')" in app_code:
            print_status("✅ GROQ_API_KEY environment variable is properly referenced", "SUCCESS")
        else:
            print_status("⚠️ GROQ_API_KEY environment variable not found in app.py", "WARNING")
        
        if "GROQ_MODEL" in app_code:
            print_status("✅ GROQ_MODEL environment variable is properly referenced", "SUCCESS")
        else:
            print_status("⚠️ GROQ_MODEL environment variable not found in app.py", "WARNING")
        
        return True
        
    except Exception as e:
        print_status(f"❌ Error checking environment variables: {e}", "ERROR")
        return False

def check_git_repository():
    """Check if this is a git repository"""
    print_status("Checking Git repository...", "INFO")
    
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--git-dir"],
            capture_output=True,
            text=True,
            cwd="."
        )
        
        if result.returncode == 0:
            print_status("✅ Git repository found", "SUCCESS")
            
            # Check if remote origin exists
            result = subprocess.run(
                ["git", "remote", "get-url", "origin"],
                capture_output=True,
                text=True,
                cwd="."
            )
            
            if result.returncode == 0:
                print_status(f"✅ Remote origin: {result.stdout.strip()}", "SUCCESS")
                return True
            else:
                print_status("⚠️ No remote origin found - you'll need to add one", "WARNING")
                return False
        else:
            print_status("❌ Not a Git repository - run 'git init' first", "ERROR")
            return False
            
    except FileNotFoundError:
        print_status("❌ Git not installed - please install Git", "ERROR")
        return False
    except Exception as e:
        print_status(f"❌ Error checking Git repository: {e}", "ERROR")
        return False

def main():
    """Main test function"""
    print_status("🚀 Trading Bot Deployment Test", "INFO")
    print_status("=" * 50, "INFO")
    
    all_tests_passed = True
    
    # Run all checks
    tests = [
        ("Directory Structure", check_directory_structure),
        ("Required Files", check_required_files),
        ("Python Dependencies", check_python_dependencies),
        ("Render Configuration", check_render_config),
        ("Flask Application", check_flask_app),
        ("Environment Variables", check_environment_variables),
        ("Git Repository", check_git_repository)
    ]
    
    results = {}
    for test_name, test_func in tests:
        print_status(f"\n--- {test_name} ---", "INFO")
        try:
            result = test_func()
            results[test_name] = result
            if not result:
                all_tests_passed = False
        except Exception as e:
            print_status(f"❌ Test failed with error: {e}", "ERROR")
            results[test_name] = False
            all_tests_passed = False
    
    # Summary
    print_status("\n" + "=" * 50, "INFO")
    print_status("📊 DEPLOYMENT TEST SUMMARY", "INFO")
    print_status("=" * 50, "INFO")
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print_status(f"{test_name}: {status}")
    
    if all_tests_passed:
        print_status("\n🎉 ALL TESTS PASSED! Your project is ready for Render deployment.", "SUCCESS")
        print_status("\nNext steps:", "INFO")
        print_status("1. Push your code to GitHub: git push origin main", "INFO")
        print_status("2. Go to https://render.com and create a new Web Service", "INFO")
        print_status("3. Connect your GitHub repository", "INFO")
        print_status("4. Set environment variables (GROQ_API_KEY, etc.)", "INFO")
        print_status("5. Deploy!", "INFO")
    else:
        print_status("\n❌ SOME TESTS FAILED. Please fix the issues above before deploying.", "ERROR")
        print_status("\nCommon fixes:", "INFO")
        print_status("- Run 'git init' if not a Git repository", "INFO")
        print_status("- Add missing files to your project", "INFO")
        print_status("- Update requirements.txt with missing packages", "INFO")
        print_status("- Configure render.yaml properly", "INFO")
    
    return 0 if all_tests_passed else 1

if __name__ == "__main__":
    sys.exit(main()) 