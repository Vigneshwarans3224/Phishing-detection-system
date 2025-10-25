#!/usr/bin/env python3
"""
PhishGuard Setup Script
This script sets up everything needed to run PhishGuard
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def print_banner():
    """Print the PhishGuard banner"""
    print("""
 ██████╗ ██╗  ██╗██╗███████╗██╗  ██╗ ██████╗ ██╗   ██╗ █████╗ ██████╗ ██████╗ 
 ██╔══██╗██║  ██║██║██╔════╝██║  ██║██╔════╝ ██║   ██║██╔══██╗██╔══██╗██╔══██╗
 ██████╔╝███████║██║███████╗███████║██║  ███╗██║   ██║███████║██████╔╝██║  ██║
 ██╔═══╝ ██╔══██║██║╚════██║██╔══██║██║   ██║██║   ██║██╔══██║██╔══██╗██║  ██║
 ██║     ██║  ██║██║███████║██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║██████╔╝
 ╚═╝     ╚═╝  ╚═╝╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ 
""")
    print("🛡️  PhishGuard - Advanced Phishing Detection System")
    print("=" * 60)

def check_python():
    """Check if Python is installed"""
    try:
        result = subprocess.run([sys.executable, '--version'], 
                              capture_output=True, text=True, check=True)
        print(f"✅ Python found: {result.stdout.strip()}")
        return True
    except:
        print("❌ Python is not installed or not in PATH")
        print("Please install Python from https://python.org")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                      check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def train_model():
    """Train the machine learning model"""
    print("\n🤖 Training machine learning model...")
    try:
        subprocess.run([sys.executable, 'train_model.py'], check=True)
        print("✅ Model trained successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to train model")
        return False

def create_launchers():
    """Create launcher files"""
    print("\n🚀 Creating launcher files...")
    
    # Check if files exist
    files_to_check = [
        'start_phishguard.bat',
        'start_phishguard.ps1', 
        'launch.html',
        'run_app.py'
    ]
    
    for file in files_to_check:
        if Path(file).exists():
            print(f"✅ {file} exists")
        else:
            print(f"⚠️  {file} not found")
    
    return True

def create_shortcuts():
    """Create desktop shortcuts"""
    print("\n📁 Creating desktop shortcuts...")
    try:
        subprocess.run([sys.executable, 'create_shortcut.py'], check=True)
        print("✅ Desktop shortcuts created")
        return True
    except subprocess.CalledProcessError:
        print("⚠️  Could not create shortcuts automatically")
        return False

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python
    if not check_python():
        input("Press Enter to exit...")
        return
    
    # Install dependencies
    if not install_dependencies():
        input("Press Enter to exit...")
        return
    
    # Train model
    if not train_model():
        input("Press Enter to exit...")
        return
    
    # Create launchers
    create_launchers()
    
    # Create shortcuts
    create_shortcuts()
    
    print("\n🎉 Setup Complete!")
    print("=" * 60)
    print("🚀 You can now launch PhishGuard using any of these methods:")
    print("   1. Double-click 'start_phishguard.bat' (Windows)")
    print("   2. Double-click 'launch.html' (All systems)")
    print("   3. Run 'python run_app.py' (Command line)")
    print("   4. Use the desktop shortcuts (if created)")
    print("\n🌐 The application will be available at: http://127.0.0.1:5000")
    
    # Ask if user wants to start now
    response = input("\n❓ Would you like to start PhishGuard now? (y/n): ").lower()
    if response in ['y', 'yes']:
        print("\n🚀 Starting PhishGuard...")
        try:
            subprocess.run([sys.executable, 'run_app.py'])
        except KeyboardInterrupt:
            print("\n👋 Thanks for using PhishGuard!")
    else:
        print("\n👋 Setup complete! You can start PhishGuard anytime.")
    
    input("\nPress Enter to exit...")

if __name__ == '__main__':
    main()
