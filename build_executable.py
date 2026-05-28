"""
Build script to create standalone executable using PyInstaller
Run: python build_executable.py
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

def build_executable():
    """Build standalone executable using PyInstaller"""
    
    print("=" * 60)
    print("PyQt6 Contact Manager - Executable Builder")
    print("=" * 60)
    
    try:
        import PyInstaller
    except ImportError:
        print("\n❌ PyInstaller not found!")
        print("Installing PyInstaller...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "PyInstaller"])
    
    main_file = "main.py"
    dist_folder = "dist"
    build_folder = "build"
    spec_file = "contact_manager.spec"
    
    print("\n🧹 Cleaning previous builds...")
    for folder in [dist_folder, build_folder]:
        if os.path.exists(folder):
            shutil.rmtree(folder)
            print(f"   Removed {folder}/")
    
    if os.path.exists(spec_file):
        os.remove(spec_file)
        print(f"   Removed {spec_file}")
    
    print("\n🔨 Building executable...")
    print("   This may take a few minutes...\n")
    
    build_cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed",
        "--name=ContactManager",
        main_file
    ]
    
    try:
        subprocess.check_call(build_cmd)
        print("\n✅ Build successful!")
        
        exe_path = None
        if sys.platform == "win32":
            exe_path = os.path.join(dist_folder, "ContactManager.exe")
        else:
            exe_path = os.path.join(dist_folder, "ContactManager")
        
        if os.path.exists(exe_path):
            print(f"\n📦 Executable created: {exe_path}")
            print(f"   Size: {os.path.getsize(exe_path) / (1024*1024):.2f} MB")
            print("\n🎉 You can now run the application!")
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Build failed: {e}")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    print("Build completed!")
    print("=" * 60)

if __name__ == "__main__":
    build_executable()
