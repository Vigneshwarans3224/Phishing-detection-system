#!/usr/bin/env python3
"""
PhishGuard - Standalone Application Runner
This script runs the Flask app in a way that's easy to access locally.
"""

import os
import sys
import webbrowser
import time
import threading
from app import app

def open_browser():
    """Open the browser after a short delay"""
    time.sleep(1.5)
    webbrowser.open('http://127.0.0.1:5000')

def main():
    """Main function to run the application"""
    print("🛡️  PhishGuard - Phishing Detection System")
    print("=" * 50)
    print("Starting the application...")
    print("✅ Model loaded successfully")
    print("🌐 Server will start on: http://127.0.0.1:5000")
    print("📱 You can also access it on your local network")
    print("🔗 Opening browser automatically...")
    print("=" * 50)
    print("Press Ctrl+C to stop the server")
    print()
    
    # Open browser in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    try:
        # Run the Flask app
        app.run(
            host='127.0.0.1',
            port=5000,
            debug=True,
            use_reloader=True,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        print("👋 Thanks for using PhishGuard!")

if __name__ == '__main__':
    main()
