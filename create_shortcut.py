#!/usr/bin/env python3
"""
Create desktop shortcuts for PhishGuard
"""

import os
import sys
import subprocess
from pathlib import Path

def create_shortcut():
    """Create desktop shortcuts for easy access"""
    
    desktop = Path.home() / "Desktop"
    current_dir = Path.cwd()
    
    print("🛡️  PhishGuard - Creating Desktop Shortcuts")
    print("=" * 50)
    
    # Create batch file shortcut
    batch_file = current_dir / "start_phishguard.bat"
    if batch_file.exists():
        print("✅ Found batch file launcher")
        
        # Create a simple VBS script to create shortcut
        vbs_content = f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{desktop}\\PhishGuard.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{batch_file}"
oLink.WorkingDirectory = "{current_dir}"
oLink.Description = "PhishGuard - Phishing Detection System"
oLink.Save
'''
        
        vbs_file = current_dir / "create_shortcut.vbs"
        with open(vbs_file, 'w') as f:
            f.write(vbs_content)
        
        try:
            subprocess.run(['cscript', str(vbs_file)], check=True, capture_output=True)
            print("✅ Desktop shortcut created: PhishGuard.lnk")
            os.remove(vbs_file)  # Clean up
        except subprocess.CalledProcessError:
            print("⚠️  Could not create desktop shortcut automatically")
            print("   You can manually create a shortcut to 'start_phishguard.bat'")
    
    # Create HTML launcher shortcut
    html_file = current_dir / "launch.html"
    if html_file.exists():
        print("✅ Found HTML launcher")
        
        # Create VBS for HTML launcher
        vbs_content = f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{desktop}\\PhishGuard Launcher.lnk"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{html_file}"
oLink.WorkingDirectory = "{current_dir}"
oLink.Description = "PhishGuard Launcher - Open in browser"
oLink.Save
'''
        
        vbs_file = current_dir / "create_html_shortcut.vbs"
        with open(vbs_file, 'w') as f:
            f.write(vbs_content)
        
        try:
            subprocess.run(['cscript', str(vbs_file)], check=True, capture_output=True)
            print("✅ HTML launcher shortcut created: PhishGuard Launcher.lnk")
            os.remove(vbs_file)  # Clean up
        except subprocess.CalledProcessError:
            print("⚠️  Could not create HTML launcher shortcut automatically")
    
    print("\n🎉 Setup Complete!")
    print("📁 Check your Desktop for PhishGuard shortcuts")
    print("🚀 You can now launch PhishGuard by double-clicking the shortcuts")

if __name__ == '__main__':
    create_shortcut()
