"""
Setup script for PyQt6 Contact Manager Application
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="pyqt6-contact-manager",
    version="1.0.0",
    author="Contact Manager Team",
    author_email="info@contactmanager.com",
    description="A professional PyQt6 contact management application with Arabic support",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/samichaabani/pyqt6-crud-app",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Office/Business",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PyQt6>=6.6.1",
        "reportlab>=4.0.7",
        "python-bidi>=0.4.2",
        "openpyxl>=3.11.0",
        "python-docx>=0.8.11",
    ],
    entry_points={
        "console_scripts": [
            "contact-manager=main:main",
        ],
    },
)
