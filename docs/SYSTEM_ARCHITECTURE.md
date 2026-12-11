# System Architecture

## Architecture

```text
Student / Teacher
        |
        v
HTML5, CSS3, JavaScript & Three.js (Frontend)
        |
        v
Django Views, DRF APIs & Channels/Daphne (ASGI)
        |
        v
Application Logic & Django ORM (15 Modular Apps)
        |
        v
SQLite Database (database/mindverse.sqlite3)
```

## Frontend (`frontend/`)
Provides the animated 3D bookshelf, student and teacher dashboards, interactive lessons, 15 educational games, quizzes, assignments, practice lab, study notes, and accessibility settings (including calm mode).

Key subdirectories:
- `pages/` — Auth, student, and teacher HTML templates
- `css/` & `js/` — Styling and interactive client logic
- `assets/` — Local educational images, audio, and PDF study notes
- `components/` — Reusable UI components

## Backend (`backend/`)
Built with Django, Django REST Framework, and Django Channels (Daphne ASGI). Handles authentication, role-based access, curriculum management, games, assessments, assignments, progress tracking, notifications, and database operations.

- `config/` — Django project settings, URL routing, ASGI/WSGI configuration
- `apps/` — 15 domain apps (`accounts`, `students`, `teachers`, `caregivers`, `curriculum`, `lessons`, `games`, `assessments`, `assignments`, `progress`, `adaptive`, `certificates`, `notifications`, `realtime`, `audit`)

## Database (`database/`)
Stores user accounts, educational content, student progress, and assessment results in SQLite (`mindverse.sqlite3`), along with schema, seed scripts, and database backups.

## Media Storage
Stores lesson images, audio, and PDF study notes locally inside `frontend/assets/`.

## Project Structure

```text
student/
├── backend/          # Django backend, apps, config, and seed/media scripts
├── frontend/         # HTML/CSS/JS/Three.js UI, assets, and study notes
├── database/         # SQLite database, schema, seeds, and backups
├── docs/             # Project documentation
├── backups/          # Local database and documentation snapshots
├── README.md         # Repository overview and quick start
└── .gitignore        # Git ignore rules
```
