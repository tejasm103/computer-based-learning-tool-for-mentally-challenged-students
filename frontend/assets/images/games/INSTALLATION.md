# Installation Guide

## Requirements
- Windows 10 or Windows 11
- Python
- Visual Studio Code
- Web browser

## Project Location
D:\student

## Start the Application

Open PowerShell and run:

cd D:\student\backend

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe manage.py migrate

.\.venv\Scripts\python.exe manage.py check

.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001

## Website
http://127.0.0.1:8001/

## Administration
http://127.0.0.1:8001/admin/

The virtual environment and requirements file must exist.
