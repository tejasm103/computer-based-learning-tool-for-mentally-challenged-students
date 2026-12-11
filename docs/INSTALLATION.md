# Installation Guide

## Requirements
- Windows 10 or Windows 11 (or compatible OS)
- Python 3.10+
- Git
- Visual Studio Code (recommended)
- Modern web browser

## 1. Clone the Repository

```powershell
git clone https://github.com/tejasm103/computer-based-learning-tool-for-mentally-challenged-students.git
cd computer-based-learning-tool-for-mentally-challenged-students
```

(On the local development machine, the project is located at `D:\student`.)

## 2. Set Up the Python Virtual Environment

Open PowerShell and navigate to `backend`:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Configure Environment Variables

Copy `backend\.env.example` to `backend\.env` and set your `DJANGO_SECRET_KEY`:

```powershell
Copy-Item .env.example .env
```

Example `.env` values:
```env
DJANGO_SECRET_KEY=replace-with-a-secure-random-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

## 4. Database Setup & Validation

Run Django migrations and system checks:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
```

## 5. Start the Application

```powershell
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```

## Website & Admin URLs
- **Application**: http://127.0.0.1:8001/
- **Django Admin**: http://127.0.0.1:8001/admin/
