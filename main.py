"""
PyQt6 CRUD Application with Arabic Support and PDF/Excel/Word Export
A complete application for managing contact information with database persistence.
"""

import sys
import json
import os
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QLineEdit, QLabel, QPushButton,
    QDateEdit, QSpinBox, QMessageBox, QFileDialog, QDialog, QDialogButtonBox,
    QFormLayout, QDateTimeEdit, QComboBox, QCheckBox
)
from PyQt6.QtCore import Qt, QDate, QSize
from PyQt6.QtGui import QFont, QIcon, QTextDocument, QColor
from reportlab.lib.pagesizes import letter, A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from bidi.algorithm import get_display
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


class ContactManager:
    """Manages contact data with JSON persistence"""
    
    def __init__(self, filename="contacts.json"):
        self.filename = filename
        self.contacts = self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_contacts(self):
        """Save contacts to JSON file"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(self.contacts, f, ensure_ascii=False, indent=2)
    
    def add_contact(self, contact):
        """Add a new contact"""
        contact['id'] = max([c.get('id', 0) for c in self.contacts] + [0]) + 1
        self.contacts.append(contact)
        self.save_contacts()
        return contact['id']
    
    def update_contact(self, contact_id, contact_data):
        """Update existing contact"""
        for i, contact in enumerate(self.contacts):
            if contact['id'] == contact_id:
                contact.update(contact_data)
                self.save_contacts()
                return True
        return False
    
    def delete_contact(self, contact_id):
        """Delete a contact"""
        self.contacts = [c for c in self.contacts if c['id'] != contact_id]
        self.save_contacts()
    
    def get_contact(self, contact_id):
        """Get a specific contact"""
        for contact in self.contacts:
            if contact['id'] == contact_id:
                return contact
        return None
    
    def search_contacts(self, query, search_field='all'):
        """Search contacts by query in specified field"""
        if not query:
            return self.contacts
        
        query_lower = query.lower()
        results = []
        
        for contact in self.contacts:
            if search_field == 'all':
                # Search in all fields
                match = any(
                    query_lower in str(contact.get(field, '')).lower()
                    for field in contact.keys()
                )
            else:
                # Search in specific field
                match = query_lower in str(contact.get(search_field, '')).lower()
            
            if match:
                results.append(contact)
        
        return results
    
    def filter_contacts(self, filters):
        """Filter contacts by multiple criteria"""
        results = self.contacts[:]
        
        if filters.get('age_min') is not None:
            results = [c for c in results if c.get('age', 0) >= filters['age_min']]
        
        if filters.get('age_max') is not None:
            results = [c for c in results if c.get('age', 0) <= filters['age_max']]
        
        if filters.get('city'):
            city_lower = filters['city'].lower()
            results = [c for c in results if city_lower in c.get('city', '').lower()]
        
        if filters.get('country'):
            country_lower = filters['country'].lower()
            results = [c for c in results if country_lower in c.get('country', '').lower()]
        
        return results


class AddEditContactDialog(QDialog):
    """Dialog for adding/editing contacts"""
    
    def __init__(self, parent=None, contact=None):
        super().__init__(parent)
        self.contact = contact
        self.init_ui()
        if contact:
            self.load_contact_data()
    
    def init_ui(self):
        """Initialize the dialog UI"""
        self.setWindowTitle("أضف/عدّل جهة اتصال" if not self.contact else "عدّل جهة اتصال")
        self.setGeometry(100, 100, 400, 550)
        
        layout = QFormLayout()
        
        # First Name
        self.first_name_input = QLineEdit()
        layout.addRow(QLabel("الاسم الأول:"), self.first_name_input)
        
        # Last Name
        self.last_name_input = QLineEdit()
        layout.addRow(QLabel("اسم العائلة:"), self.last_name_input)
        
        # Phone Number
        self.phone_input = QLineEdit()
        layout.addRow(QLabel("رقم الهاتف:"), self.phone_input)
        
        # Age
        self.age_input = QSpinBox()
        self.age_input.setMinimum(0)
        self.age_input.setMaximum(150)
        layout.addRow(QLabel("العمر:"), self.age_input)
        
        # Date of Birth
        self.birth_date_input = QDateEdit()
        self.birth_date_input.setCalendarPopup(True)
        self.birth_date_input.setDate(QDate.currentDate())
        layout.addRow(QLabel("تاريخ الميلاد:"), self.birth_date_input)
        
        # Email
        self.email_input = QLineEdit()
        layout.addRow(QLabel("البريد الإلكتروني:"), self.email_input)
        
        # Address
        self.address_input = QLineEdit()
        layout.addRow(QLabel("العنوان:"), self.address_input)
        
        # City
        self.city_input = QLineEdit()
        layout.addRow(QLabel("المدينة:"), self.city_input)
        
        # Country
        self.country_input = QLineEdit()
        layout.addRow(QLabel("البلد:"), self.country_input)
        
        # Notes
        self.notes_input = QLineEdit()
        layout.addRow(QLabel("ملاحظات:"), self.notes_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        save_btn = QPushButton("حفظ")
        cancel_btn = QPushButton("إلغاء")
        
        save_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addRow(button_layout)
        self.setLayout(layout)
    
    def load_contact_data(self):
        """Load contact data into form"""
        if self.contact:
            self.first_name_input.setText(self.contact.get('first_name', ''))
            self.last_name_input.setText(self.contact.get('last_name', ''))
            self.phone_input.setText(self.contact.get('phone', ''))
            self.age_input.setValue(self.contact.get('age', 0))
            
            birth_date = self.contact.get('birth_date', '')
            if birth_date:
                self.birth_date_input.setDate(QDate.fromString(birth_date, "yyyy-MM-dd"))
            
            self.email_input.setText(self.contact.get('email', ''))
            self.address_input.setText(self.contact.get('address', ''))
            self.city_input.setText(self.contact.get('city', ''))
            self.country_input.setText(self.contact.get('country', ''))
            self.notes_input.setText(self.contact.get('notes', ''))
    
    def get_contact_data(self):
        """Get contact data from form"""
        return {
            'first_name': self.first_name_input.text(),
            'last_name': self.last_name_input.text(),
            'phone': self.phone_input.text(),
            'age': self.age_input.value(),
            'birth_date': self.birth_date_input.date().toString("yyyy-MM-dd"),
            'email': self.email_input.text(),
            'address': self.address_input.text(),
            'city': self.city_input.text(),
            'country': self.country_input.text(),
            'notes': self.notes_input.text()
        }


class FilterDialog(QDialog):
    """Dialog for filtering contacts"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        """Initialize the filter dialog UI"""
        self.setWindowTitle("تصفية جهات الاتصال")
        self.setGeometry(100, 100, 350, 300)
        
        layout = QFormLayout()
        
        # Age Range
        age_layout = QHBoxLayout()
        self.age_min_input = QSpinBox()
        self.age_min_input.setMinimum(0)
        self.age_min_input.setMaximum(150)
        self.age_min_input.setValue(0)
        
        self.age_max_input = QSpinBox()
        self.age_max_input.setMinimum(0)
        self.age_max_input.setMaximum(150)
        self.age_max_input.setValue(150)
        
        age_layout.addWidget(QLabel("من:"))
        age_layout.addWidget(self.age_min_input)
        age_layout.addWidget(QLabel("إلى:"))
        age_layout.addWidget(self.age_max_input)
        
        layout.addRow(QLabel("العمر:"), age_layout)
        
        # City
        self.city_input = QLineEdit()
        layout.addRow(QLabel("المدينة:"), self.city_input)
        
        # Country
        self.country_input = QLineEdit()
        layout.addRow(QLabel("البلد:"), self.country_input)
        
        # Buttons
        button_layout = QHBoxLayout()
        apply_btn = QPushButton("تطبيق")
        cancel_btn = QPushButton("إلغاء")
        clear_btn = QPushButton("حذف المرشحات")
        
        apply_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        clear_btn.clicked.connect(self.clear_filters)
        
        button_layout.addWidget(apply_btn)
        button_layout.addWidget(cancel_btn)
        button_layout.addWidget(clear_btn)
        
        layout.addRow(button_layout)
        self.setLayout(layout)
    
    def clear_filters(self):
        """Clear all filters"""
        self.age_min_input.setValue(0)
        self.age_max_input.setValue(150)
        self.city_input.clear()
        self.country_input.clear()
        self.accept()
    
    def get_filters(self):
        """Get filter criteria"""
        return {
            'age_min': self.age_min_input.value() if self.age_min_input.value() > 0 else None,
            'age_max': self.age_max_input.value() if self.age_max_input.value() < 150 else None,
            'city': self.city_input.text() if self.city_input.text() else None,
            'country': self.country_input.text() if self.country_input.text() else None,
        }


class ContactCRUDApp(QMainWindow):
    """Main CRUD Application Window"""
    
    def __init__(self):
        super().__init__()
        self.contact_manager = ContactManager()
        self.current_contacts = self.contact_manager.contacts[:]
        self.init_ui()
        self.load_table()
    
    def init_ui(self):
        """Initialize the main UI"""
        self.setWindowTitle("تطبيق إدارة جهات الاتصال")
        self.setGeometry(100, 100, 1400, 800)
        
        # Set Arabic font
        font = QFont("Arial")
        font.setPointSize(10)
        self.setFont(font)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        
        # Title
        title = QLabel("إدارة جهات الاتصال")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        
        # Search and Filter Layout
        search_layout = QHBoxLayout()
        
        # Search Box
        search_layout.addWidget(QLabel("البحث:"))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("ابحث عن جهة اتصال...")
        self.search_input.textChanged.connect(self.on_search)
        search_layout.addWidget(self.search_input)
        
        # Search Field Selector
        search_layout.addWidget(QLabel("في:"))
        self.search_field = QComboBox()
        self.search_field.addItems([
            "الكل",
            "الاسم الأول",
            "اسم العائلة",
            "رقم الهاتف",
            "البريد الإلكتروني",
            "المدينة",
            "البلد"
        ])
        self.search_field.currentTextChanged.connect(self.on_search)
        search_layout.addWidget(self.search_field)
        
        # Filter Button
        filter_btn = QPushButton("تصفية متقدمة")
        filter_btn.clicked.connect(self.open_filter_dialog)
        search_layout.addWidget(filter_btn)
        
        # Clear Search Button
        clear_search_btn = QPushButton("مسح البحث")
        clear_search_btn.clicked.connect(self.clear_search)
        search_layout.addWidget(clear_search_btn)
        
        main_layout.addLayout(search_layout)
        
        # Button layout
        button_layout = QHBoxLayout()
        
        add_btn = QPushButton("إضافة جهة اتصال")
        edit_btn = QPushButton("تعديل")
        delete_btn = QPushButton("حذف")
        refresh_btn = QPushButton("تحديث")
        
        add_btn.clicked.connect(self.add_contact)
        edit_btn.clicked.connect(self.edit_contact)
        delete_btn.clicked.connect(self.delete_contact)
        refresh_btn.clicked.connect(self.load_table)
        
        button_layout.addWidget(add_btn)
        button_layout.addWidget(edit_btn)
        button_layout.addWidget(delete_btn)
        button_layout.addWidget(refresh_btn)
        
        main_layout.addLayout(button_layout)
        
        # Export layout
        export_layout = QHBoxLayout()
        export_layout.addWidget(QLabel("تصدير إلى:"))
        
        export_pdf_btn = QPushButton("PDF")
        export_excel_btn = QPushButton("Excel")
        export_word_btn = QPushButton("Word")
        
        export_pdf_btn.clicked.connect(self.export_to_pdf)
        export_excel_btn.clicked.connect(self.export_to_excel)
        export_word_btn.clicked.connect(self.export_to_word)
        
        export_layout.addWidget(export_pdf_btn)
        export_layout.addWidget(export_excel_btn)
        export_layout.addWidget(export_word_btn)
        
        main_layout.addLayout(export_layout)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(10)
        self.table.setHorizontalHeaderLabels([
            "المعرف",
            "الاسم الأول",
            "اسم العائلة",
            "رقم الهاتف",
            "العمر",
            "تاريخ الميلاد",
            "البريد الإلكتروني",
            "العنوان",
            "المدينة",
            "البلد"
        ])
        self.table.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        main_layout.addWidget(self.table)
        
        # Status bar
        self.statusBar().showMessage("جاهز")
        
        central_widget.setLayout(main_layout)
    
    def load_table(self, contacts=None):
        """Load contacts into table"""
        if contacts is None:
            contacts = self.current_contacts
        
        self.table.setRowCount(0)
        
        for contact in contacts:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            
            self.table.setItem(row_position, 0, QTableWidgetItem(str(contact.get('id', ''))))
            self.table.setItem(row_position, 1, QTableWidgetItem(contact.get('first_name', '')))
            self.table.setItem(row_position, 2, QTableWidgetItem(contact.get('last_name', '')))
            self.table.setItem(row_position, 3, QTableWidgetItem(contact.get('phone', '')))
            self.table.setItem(row_position, 4, QTableWidgetItem(str(contact.get('age', ''))))
            self.table.setItem(row_position, 5, QTableWidgetItem(contact.get('birth_date', '')))
            self.table.setItem(row_position, 6, QTableWidgetItem(contact.get('email', '')))
            self.table.setItem(row_position, 7, QTableWidgetItem(contact.get('address', '')))
            self.table.setItem(row_position, 8, QTableWidgetItem(contact.get('city', '')))
            self.table.setItem(row_position, 9, QTableWidgetItem(contact.get('country', '')))
        
        self.statusBar().showMessage(f"عدد جهات الاتصال: {len(contacts)}")
    
    def on_search(self):
        """Handle search input"""
        search_query = self.search_input.text()
        search_field_map = {
            "الكل": "all",
            "الاسم الأول": "first_name",
            "اسم العائلة": "last_name",
            "رقم الهاتف": "phone",
            "البريد الإلكتروني": "email",
            "المدينة": "city",
            "البلد": "country"
        }
        
        field = search_field_map.get(self.search_field.currentText(), "all")
        results = self.contact_manager.search_contacts(search_query, field)
        self.current_contacts = results
        self.load_table(results)
    
    def clear_search(self):
        """Clear search and show all contacts"""
        self.search_input.clear()
        self.current_contacts = self.contact_manager.contacts[:]
        self.load_table()
    
    def open_filter_dialog(self):
        """Open filter dialog"""
        dialog = FilterDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            filters = dialog.get_filters()
            filters = {k: v for k, v in filters.items() if v is not None}
            
            results = self.contact_manager.filter_contacts(filters)
            self.current_contacts = results
            self.load_table(results)
    
    def add_contact(self):
        """Add a new contact"""
        dialog = AddEditContactDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            contact_data = dialog.get_contact_data()
            self.contact_manager.add_contact(contact_data)
            self.current_contacts = self.contact_manager.contacts[:]
            self.load_table()
            QMessageBox.information(self, "نجاح", "تمت إضافة جهة الاتصال بنجاح!")
    
    def edit_contact(self):
        """Edit selected contact"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "تحذير", "يرجى اختيار جهة اتصال لتعديلها")
            return
        
        contact_id = int(self.table.item(selected_row, 0).text())
        contact = self.contact_manager.get_contact(contact_id)
        
        dialog = AddEditContactDialog(self, contact)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            contact_data = dialog.get_contact_data()
            self.contact_manager.update_contact(contact_id, contact_data)
            self.current_contacts = self.contact_manager.contacts[:]
            self.load_table()
            QMessageBox.information(self, "نجاح", "تم تحديث جهة الاتصال بنجاح!")
    
    def delete_contact(self):
        """Delete selected contact"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "تحذير", "يرجى اختيار جهة اتصال لحذفها")
            return
        
        contact_id = int(self.table.item(selected_row, 0).text())
        
        reply = QMessageBox.question(
            self, "تأكيد الحذف",
            "هل أنت متأكد من حذف هذه جهة الاتصال؟",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.contact_manager.delete_contact(contact_id)
            self.current_contacts = self.contact_manager.contacts[:]
            self.load_table()
            QMessageBox.information(self, "نجاح", "تم حذف جهة الاتصال بنجاح!")
    
    def export_to_pdf(self):
        """Export contacts to PDF"""
        if not self.current_contacts:
            QMessageBox.warning(self, "تحذير", "لا توجد جهات اتصال لتصديرها")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "حفظ PDF", "", "PDF Files (*.pdf)"
        )
        
        if file_path:
            try:
                self.create_pdf(file_path)
                QMessageBox.information(self, "نجاح", f"تم تصدير PDF بنجاح!\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"خطأ في تصدير PDF: {str(e)}")
    
    def export_to_excel(self):
        """Export contacts to Excel"""
        if not self.current_contacts:
            QMessageBox.warning(self, "تحذير", "لا توجد جهات اتصال لتصديرها")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "حفظ Excel", "", "Excel Files (*.xlsx)"
        )
        
        if file_path:
            try:
                self.create_excel(file_path)
                QMessageBox.information(self, "نجاح", f"تم تصدير Excel بنجاح!\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"خطأ في تصدير Excel: {str(e)}")
    
    def export_to_word(self):
        """Export contacts to Word"""
        if not self.current_contacts:
            QMessageBox.warning(self, "تحذير", "لا توجد جهات اتصال لتصديرها")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "حفظ Word", "", "Word Files (*.docx)"
        )
        
        if file_path:
            try:
                self.create_word(file_path)
                QMessageBox.information(self, "نجاح", f"تم تصدير Word بنجاح!\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"خطأ في تصدير Word: {str(e)}")
    
    def create_pdf(self, filename):
        """Create PDF file with contacts"""
        doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=30, leftMargin=30,
                               topMargin=30, bottomMargin=18)
        story = []
        
        style = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=style['Heading1'],
            fontSize=20,
            textColor=colors.HexColor('#1f4e78'),
            alignment=TA_CENTER,
            spaceAfter=20
        )
        title = Paragraph(get_display("إدارة جهات الاتصال"), title_style)
        story.append(title)
        story.append(Spacer(1, 12))
        
        date_text = f"التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        date_style = ParagraphStyle(
            'DateStyle',
            parent=style['Normal'],
            alignment=TA_CENTER,
            spaceAfter=20
        )
        story.append(Paragraph(date_text, date_style))
        story.append(Spacer(1, 12))
        
        table_data = [[
            get_display("المعرف"),
            get_display("الاسم الأول"),
            get_display("اسم العائلة"),
            get_display("رقم الهاتف"),
            get_display("العمر"),
            get_display("تاريخ الميلاد"),
            get_display("البريد الإلكتروني"),
        ]]
        
        for contact in self.current_contacts:
            table_data.append([
                str(contact.get('id', '')),
                get_display(contact.get('first_name', '')),
                get_display(contact.get('last_name', '')),
                contact.get('phone', ''),
                str(contact.get('age', '')),
                contact.get('birth_date', ''),
                contact.get('email', ''),
            ])
        
        table = Table(table_data, colWidths=[0.6*inch, 1*inch, 1*inch, 1.2*inch, 0.6*inch, 1*inch, 1.2*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f4e78')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        story.append(table)
        doc.build(story)
    
    def create_excel(self, filename):
        """Create Excel file with contacts"""
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "جهات الاتصال"
        ws.right_to_left = True
        
        header_fill = PatternFill(start_color="1f4e78", end_color="1f4e78", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF", size=12)
        border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )
        
        headers = ["المعرف", "الاسم الأول", "اسم العائلة", "رقم الهاتف", "العمر",
                  "تاريخ الميلاد", "البريد الإلكتروني", "العنوان", "المدينة", "البلد"]
        
        for col, header in enumerate(headers, 1):
            cell = ws.cell(row=1, column=col, value=header)
            cell.fill = header_fill
            cell.font = header_font
            cell.border = border
            cell.alignment = Alignment(horizontal='center', vertical='center')
        
        for row_idx, contact in enumerate(self.current_contacts, 2):
            ws.cell(row=row_idx, column=1, value=contact.get('id', ''))
            ws.cell(row=row_idx, column=2, value=contact.get('first_name', ''))
            ws.cell(row=row_idx, column=3, value=contact.get('last_name', ''))
            ws.cell(row=row_idx, column=4, value=contact.get('phone', ''))
            ws.cell(row=row_idx, column=5, value=contact.get('age', ''))
            ws.cell(row=row_idx, column=6, value=contact.get('birth_date', ''))
            ws.cell(row=row_idx, column=7, value=contact.get('email', ''))
            ws.cell(row=row_idx, column=8, value=contact.get('address', ''))
            ws.cell(row=row_idx, column=9, value=contact.get('city', ''))
            ws.cell(row=row_idx, column=10, value=contact.get('country', ''))
            
            for col in range(1, 11):
                cell = ws.cell(row=row_idx, column=col)
                cell.border = border
                cell.alignment = Alignment(horizontal='center', vertical='center')
        
        column_widths = [8, 12, 12, 14, 8, 14, 18, 15, 12, 12]
        for col, width in enumerate(column_widths, 1):
            ws.column_dimensions[openpyxl.utils.get_column_letter(col)].width = width
        
        wb.save(filename)
    
    def create_word(self, filename):
        """Create Word document with contacts"""
        doc = Document()
        
        section = doc.sections[0]
        sectPr = section._sectPr
        bidi = OxmlElement('w:bidi')
        sectPr.append(bidi)
        
        title = doc.add_paragraph()
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title_run = title.add_run("إدارة جهات الاتصال")
        title_run.font.size = Pt(18)
        title_run.font.bold = True
        title_run.font.color.rgb = RGBColor(31, 78, 120)
        
        date_para = doc.add_paragraph()
        date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        date_run = date_para.add_run(f"التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        date_run.font.size = Pt(11)
        
        doc.add_paragraph()
        
        table = doc.add_table(rows=1, cols=10)
        table.style = 'Light Grid Accent 1'
        
        header_cells = table.rows[0].cells
        headers = ["المعرف", "الاسم الأول", "اسم العائلة", "رقم الهاتف", "العمر",
                  "تاريخ الميلاد", "البريد الإلكتروني", "العنوان", "المدينة", "البلد"]
        
        for i, header_text in enumerate(headers):
            header_cells[i].text = header_text
            for paragraph in header_cells[i].paragraphs:
                for run in paragraph.runs:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(255, 255, 255)
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            shading_elm = OxmlElement('w:shd')
            shading_elm.set(qn('w:fill'), '1f4e78')
            header_cells[i]._element.get_or_add_tcPr().append(shading_elm)
        
        for contact in self.current_contacts:
            row_cells = table.add_row().cells
            row_data = [
                str(contact.get('id', '')),
                contact.get('first_name', ''),
                contact.get('last_name', ''),
                contact.get('phone', ''),
                str(contact.get('age', '')),
                contact.get('birth_date', ''),
                contact.get('email', ''),
                contact.get('address', ''),
                contact.get('city', ''),
                contact.get('country', '')
            ]
            
            for i, cell_text in enumerate(row_data):
                row_cells[i].text = cell_text
                for paragraph in row_cells[i].paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        doc.save(filename)


def main():
    """Main entry point"""
    app = QApplication(sys.argv)
    window = ContactCRUDApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
