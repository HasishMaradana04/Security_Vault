#!/usr/bin/env python
"""
Quick start script for the Secure Vault web application
"""
import subprocess
import sys
import os
import webbrowser
import time

print("\n" + "="*70)
print("  QUANTUM-RESISTANT SECURE RECORD VAULT")
print("  Web Application Launcher")
print("="*70)

# Change to the script directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("\n🔍 Pre-flight checks...")

# Check if Flask is installed
try:
    import flask
    print("  ✓ Flask is installed")
except ImportError:
    print("  ✗ Flask not found. Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

# Check if cryptography is installed
try:
    import cryptography
    print("  ✓ Cryptography library is installed")
except ImportError:
    print("  ✗ Cryptography not found. Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

print("\n🚀 Starting web server...")
print("📍 URL: http://localhost:5000")
print("\n⚡ The browser will open automatically in 3 seconds...")
print("   Press Ctrl+C to stop the server\n")

# Open browser after a delay
def open_browser():
    time.sleep(3)
    webbrowser.open('http://localhost:5000')

import threading
browser_thread = threading.Thread(target=open_browser)
browser_thread.daemon = True
browser_thread.start()

# Start Flask app
try:
    subprocess.run([sys.executable, "web_app/app.py"])
except KeyboardInterrupt:
    print("\n\n👋 Server stopped. Goodbye!\n")
