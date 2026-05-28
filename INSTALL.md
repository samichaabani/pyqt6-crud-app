# Installation Guide - PyQt6 Contact Manager

## 📋 System Requirements

- **Python**: 3.8 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: Minimum 2GB
- **Disk Space**: Minimum 100MB

## 🚀 Installation Methods

### Method 1: Direct Installation from GitHub

```bash
# Clone the repository
git clone https://github.com/samichaabani/pyqt6-crud-app.git
cd pyqt6-crud-app

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Method 2: Using Setup.py

```bash
# Clone the repository
git clone https://github.com/samichaabani/pyqt6-crud-app.git
cd pyqt6-crud-app

# Install the package
pip install .

# Run the application
contact-manager
```

### Method 3: Editable Installation (Development)

```bash
# Clone the repository
git clone https://github.com/samichaabani/pyqt6-crud-app.git
cd pyqt6-crud-app

# Install in editable mode
pip install -e .

# Run the application
python main.py
```

## 🐍 Virtual Environment Setup (Recommended)

### On Windows

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py

# Deactivate when done
deactivate
```

### On macOS/Linux

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py

# Deactivate when done
deactivate
```

## 📦 Build Standalone Executable

```bash
pip install PyInstaller
python build_executable.py
```

The executable will be created in `dist/ContactManager.exe`

## 🔧 Troubleshooting

### Issue: "No module named PyQt6"
**Solution:**
```bash
pip install PyQt6 --upgrade
```

### Issue: "python-bidi not found"
**Solution:**
```bash
pip install python-bidi
```

---

For more details, see README.md
