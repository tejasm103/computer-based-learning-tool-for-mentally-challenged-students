# MindVerse — Inclusive Learning Lab

**Computer-Based Learning Tool for Mentally Challenged Students**

MindVerse is a computer-based inclusive educational platform designed to support students with intellectual and developmental disabilities. It combines visual learning, multilingual audio (English, Kannada, and Hindi), interactive educational games, academic lessons, practical life skills, assessments, and teacher progress monitoring in a calm, accessible, self-paced environment.

---

## Key Features

- **Animated 3D Bookshelf** built with Three.js
- **Role-Based Authentication & Account Approval** for students, teachers, caregivers, and admins
- **60 Learning Subjects** across **6 Curriculum Levels** (Foundation to Expert)
- **Interactive Book-Style Lessons** with real-world educational photographs and voice-assisted learning
- **Multilingual Support**: English, Kannada, and Hindi
- **15 Educational Games** (Colour Find, Animal Discovery, Mathematics, Picture Memory, Jigsaw Puzzle, Road Safety, Daily Routine, Hygiene Hero, Emotion Explorer, etc.)
- **Learning Video Library & PDF Study Notes**
- **Interactive Quizzes, Assignments & Practice Laboratory**
- **Teacher Monitoring Dashboard** & student learning results
- **Accessibility Settings & Calm Mode** to reduce visual animations
- **Local SQLite Database Storage** for offline-friendly classroom use

---

## Technology Stack

- **Frontend:** HTML5, CSS3, JavaScript, Three.js
- **Backend:** Python, Django, Django REST Framework, Django Channels (Daphne)
- **Database:** SQLite (`database/mindverse.sqlite3`)
- **Supporting Libraries:** Pillow, Requests, ReportLab, gTTS, edge-tts, deep-translator

---

## Project Structure

```text
├── backend/          # Django project (config/, apps/, manage.py, requirements.txt)
├── frontend/         # Templates, CSS, JS, Three.js bookshelf, images & PDF notes
├── database/         # SQLite database, schema, seed scripts & backups
├── docs/             # Full project documentation
├── backups/          # Database and documentation snapshots
└── README.md
```

---

## Quick Start

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/tejasm103/computer-based-learning-tool-for-mentally-challenged-students.git
   cd computer-based-learning-tool-for-mentally-challenged-students
   ```

2. **Create and activate a virtual environment, then install dependencies:**
   ```powershell
   cd backend
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. **Configure environment variables:**
   Copy `backend\.env.example` to `backend\.env` and set `DJANGO_SECRET_KEY`.

4. **Run migrations, validate, and start the server:**
   ```powershell
   .\.venv\Scripts\python.exe manage.py migrate
   .\.venv\Scripts\python.exe manage.py check
   .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
   ```

5. **Open in browser:**
   - App: http://127.0.0.1:8001/
   - Admin: http://127.0.0.1:8001/admin/

---

## Documentation

Detailed documentation is available in the [`docs/`](docs/README.md) folder:

- [Main Documentation](docs/README.md)
- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Installation Guide](docs/INSTALLATION.md)
- [System Architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Database Schema](docs/DATABASE_SCHEMA.md)
- [Learning Curriculum](docs/LEARNING_CURRICULUM.md)
- [Educational Games](docs/GAMES_DOCUMENTATION.md)
- [Student User Guide](docs/STUDENT_USER_GUIDE.md)
- [Teacher User Guide](docs/TEACHER_USER_GUIDE.md)
- [Security and Privacy](docs/SECURITY.md)
- [System Testing](docs/TESTING.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Image Credits](docs/IMAGE_CREDITS.md)
- [Future Scope](docs/FUTURE_SCOPE.md)
