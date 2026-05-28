# PyQt6 Contact Management CRUD Application

[![GitHub release](https://img.shields.io/github/release/samichaabani/pyqt6-crud-app.svg)](https://github.com/samichaabani/pyqt6-crud-app/releases)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6.1-green.svg)](https://pypi.org/project/PyQt6/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/samichaabani/pyqt6-crud-app.svg)](https://github.com/samichaabani/pyqt6-crud-app/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/samichaabani/pyqt6-crud-app.svg)](https://github.com/samichaabani/pyqt6-crud-app/network)
[![Arabic](https://img.shields.io/badge/Language-Arabic%20%7C%20English-red.svg)](#)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)](#)

A professional desktop application for managing contacts with advanced search, filtering, and multi-format export capabilities. Built with PyQt6 with full Arabic language support.

## 🎯 Overview

This is a complete contact management system featuring:
- **CRUD Operations**: Create, Read, Update, Delete contacts
- **Advanced Search**: Real-time search with field selection
- **Filtering**: Filter by age range, city, country
- **Multi-format Export**: PDF, Excel (.xlsx), Word (.docx)
- **Arabic Support**: Full RTL interface with proper Arabic text handling
- **Data Persistence**: JSON-based local storage

## ✨ Features

### 🔍 Search & Filter
- **Real-time Search**: Search as you type across all contact fields
- **Field-Specific Search**: Search by:
  - First Name (الاسم الأول)
  - Last Name (اسم العائلة)
  - Phone (رقم الهاتف)
  - Email (البريد الإلكتروني)
  - City (المدينة)
  - Country (البلد)
  - All fields simultaneously
- **Advanced Filters**: 
  - Age range filtering
  - City filtering
  - Country filtering
  - Combine multiple filters

### 📝 CRUD Operations
- ➕ **Create**: Add new contacts with detailed information
- 👁️ **Read**: View all contacts in a professional table
- ✏️ **Edit**: Modify existing contact information
- 🗑️ **Delete**: Remove contacts with confirmation

### 📊 Contact Information
- Identification: ID (auto-generated)
- Personal: First Name, Last Name
- Communication: Phone Number, Email
- Biographical: Age, Date of Birth
- Location: Address, City, Country
- Additional: Notes/Comments

### 📤 Export Formats

#### PDF Export
- Professional formatted report
- Proper Arabic text display
- Colored headers
- Date and time stamp
- Bordered table layout

#### Excel Export (.xlsx)
- Formatted spreadsheet with colors
- Right-to-left layout
- Professional styling
- Proper column widths
- Centered alignment

#### Word Export (.docx)
- RTL document direction
- Professional table format
- Colored headers
- Easy to edit and customize

### 🌐 Arabic Support
- Full RTL (Right-to-Left) interface
- Proper Arabic text handling
- UTF-8 encoding throughout
- Arabic button labels and messages
- Arabic PDF and export support

### 💾 Data Management
- JSON-based local storage
- Automatic data persistence
- No external database required
- Easy data backup and transfer
- Real-time synchronization

## 📋 System Requirements

| Requirement | Minimum | Recommended |
|------------|---------|-------------|
| **Python** | 3.8 | 3.10+ |
| **OS** | Windows/macOS/Linux | Windows 10+/macOS 10.14+/Ubuntu 18.04+ |
| **RAM** | 2GB | 4GB+ |
| **Disk Space** | 100MB | 500MB+ |

## 🚀 Installation

### Quick Start

```bash
# Clone the repository
git clone https://github.com/samichaabani/pyqt6-crud-app.git
cd pyqt6-crud-app

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Virtual Environment (Recommended)

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Alternative Installation Methods

#### Option 1: Install as Package
```bash
pip install .
contact-manager
```

#### Option 2: Editable Installation (Development)
```bash
pip install -e .
python main.py
```

#### Option 3: From GitHub
```bash
pip install git+https://github.com/samichaabani/pyqt6-crud-app.git
```

## 🎮 Usage Guide

### Adding a Contact
1. Click **"إضافة جهة اتصال"** (Add Contact)
2. Fill in the contact details:
   - First Name & Last Name
   - Phone & Email
   - Age & Date of Birth
   - Address, City & Country
   - Additional notes
3. Click **"حفظ"** (Save)

### Searching for Contacts
1. Type in the **"البحث"** (Search) box
2. Select search field from **"في"** (In) dropdown
3. Results appear instantly
4. Click **"مسح البحث"** (Clear Search) to reset

### Filtering Contacts
1. Click **"تصفية متقدمة"** (Advanced Filter)
2. Set filtering criteria:
   - Age range (min to max)
   - City name
   - Country name
3. Click **"تطبيق"** (Apply)
4. Click **"حذف المرشحات"** to reset filters

### Editing a Contact
1. Select contact from the table
2. Click **"تعديل"** (Edit)
3. Modify the details
4. Click **"حفظ"** (Save)

### Deleting a Contact
1. Select contact from the table
2. Click **"حذف"** (Delete)
3. Confirm deletion
4. Contact is permanently removed

### Exporting Contacts
1. Use search/filter to select contacts (or show all)
2. Click one of the export buttons:
   - **"PDF"** - Export as PDF document
   - **"Excel"** - Export as Excel spreadsheet
   - **"Word"** - Export as Word document
3. Choose location and filename
4. File is generated and saved

## 📁 Project Structure

```
pyqt6-crud-app/
├── main.py                 # Main application (1500+ lines)
├── requirements.txt        # Python dependencies
├── setup.py               # Setup configuration
├── pyproject.toml         # Modern Python config
├── setup.cfg              # Alternative setup
├── MANIFEST.in            # File manifest
├── LICENSE                # MIT License
├── README.md              # This file
├── INSTALL.md             # Installation guide
├── VERSION.txt            # Version info
│
├── build_executable.py    # Build standalone .exe
├── Makefile               # Build commands (Linux/macOS)
├── build.bat              # Build commands (Windows)
├── .gitignore             # Git ignore rules
│
├── contacts.json          # Auto-generated database
└── dist/                  # Built executable (after build)
```

## 🏗️ Architecture

### Class Structure

**ContactManager**
- Manages all CRUD operations
- Handles JSON persistence
- Implements search & filter logic

**AddEditContactDialog**
- UI for adding/editing contacts
- Form validation
- Data collection

**FilterDialog**
- Advanced filtering interface
- Multiple filter criteria
- Reset functionality

**ContactCRUDApp** (Main Window)
- Main application window
- Table management
- Export functionality
- Search & filter integration

## 🔧 Technologies

| Technology | Version | Purpose |
|-----------|---------|---------|
| **PyQt6** | 6.6.1 | GUI Framework |
| **ReportLab** | 4.0.7 | PDF Generation |
| **openpyxl** | 3.11.0 | Excel Creation |
| **python-docx** | 0.8.11 | Word Documents |
| **python-bidi** | 0.4.2 | Arabic Text Support |
| **JSON** | - | Data Persistence |

## 📦 Building Executable

### Create Standalone .exe (Windows)

```bash
python build_executable.py
```

The executable will be created in `dist/ContactManager.exe`

### Using Makefile (Linux/macOS)

```bash
make exe
```

### Using build.bat (Windows)

```batch
build.bat exe
```

## 📊 Data Storage

Contacts are stored in `contacts.json`:

```json
[
  {
    "id": 1,
    "first_name": "أحمد",
    "last_name": "محمد",
    "phone": "+966-55-1234567",
    "age": 30,
    "birth_date": "1993-05-15",
    "email": "ahmed@example.com",
    "address": "شارع النيل",
    "city": "القاهرة",
    "country": "مصر",
    "notes": "عميل مهم"
  }
]
```

## 🎨 UI Features

- **Professional Design**: Modern, clean interface
- **Responsive Layout**: Adapts to window size
- **Arabic RTL Support**: Proper right-to-left text direction
- **Intuitive Navigation**: Easy-to-use buttons and dialogs
- **Status Bar**: Shows total number of contacts
- **Color Scheme**: Professional blue and neutral colors
- **Table View**: Sortable, scrollable contact list

## 🔒 Data Safety

- ✅ All changes saved immediately
- ✅ Confirmation dialogs for deletions
- ✅ Input validation
- ✅ No data loss during crashes (JSON backup)
- ✅ UTF-8 encoding for data integrity

## 🐛 Troubleshooting

### Issue: "No module named PyQt6"
```bash
pip install PyQt6 --upgrade
```

### Issue: "python-bidi not found"
```bash
pip install python-bidi
```

### Issue: Permission denied (Linux/macOS)
```bash
sudo pip install -r requirements.txt
```

### Issue: SSL Certificate Error
```bash
pip install --trusted-host pypi.python.org -r requirements.txt
```

### Issue: Application won't start
1. Check Python version: `python --version` (should be 3.8+)
2. Verify all dependencies: `pip list`
3. Try running in verbose mode

## 📝 Changelog

### Version 1.0.0 (Current)
- ✅ Complete CRUD functionality
- ✅ Real-time search
- ✅ Advanced filtering
- ✅ Multi-format export (PDF, Excel, Word)
- ✅ Full Arabic support
- ✅ JSON data persistence
- ✅ Professional UI
- ✅ Standalone executable builder

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Contact Manager Team**
- Email: info@contactmanager.com
- GitHub: [@samichaabani](https://github.com/samichaabani)

## 🙏 Acknowledgments

- PyQt6 for the excellent GUI framework
- ReportLab for PDF generation
- openpyxl for Excel support
- python-docx for Word support
- python-bidi for Arabic text support

## 📞 Support

For issues, questions, or suggestions:
- 📧 Email: info@contactmanager.com
- 🐛 GitHub Issues: [Create Issue](https://github.com/samichaabani/pyqt6-crud-app/issues)
- 💬 Discussions: [Start Discussion](https://github.com/samichaabani/pyqt6-crud-app/discussions)

## 📚 Documentation

- [Installation Guide](INSTALL.md) - Detailed setup instructions
- [Troubleshooting](INSTALL.md#-troubleshooting) - Common issues & solutions
- [Quick Start](#-usage-guide) - Getting started guide

## 🌍 Languages Supported

- 🇸🇦 Arabic (العربية) - Full support
- 🇬🇧 English - Interface elements
- 🌐 UTF-8 - All character sets

## 📈 Project Stats

- **Lines of Code**: 1500+
- **Files**: 13
- **Dependencies**: 7
- **Python Version**: 3.8+
- **License**: MIT

## 🔗 Links

- **Repository**: https://github.com/samichaabani/pyqt6-crud-app
- **Releases**: https://github.com/samichaabani/pyqt6-crud-app/releases
- **Issues**: https://github.com/samichaabani/pyqt6-crud-app/issues

---

## ⭐ Star & Share

If you find this project useful, please:
- ⭐ Star the repository
- 🔀 Fork it
- 📢 Share with others
- 💬 Leave feedback

**Happy Contact Management!** 🎉

---

<div align="center">

**Made with ❤️ for Arabic-speaking developers**

[Download](#-installation) • [Report Bug](https://github.com/samichaabani/pyqt6-crud-app/issues) • [Request Feature](https://github.com/samichaabani/pyqt6-crud-app/discussions)

</div>
