# Troubleshooting

## Server Not Running
cd D:\student\backend

.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001

## Missing Python Package
Install the required package using the virtual environment.

## Database Errors
Back up the database and run:

.\.venv\Scripts\python.exe manage.py migrate

## CSS Not Updating
Save the file and press Ctrl + F5 in the browser.

## Images Not Showing
Check the image filename, static path and database record.

## Audio Not Working
Check audio files, browser settings and voice availability.

## Template Errors
Check Django template names and template directories.

## General Validation
.\.venv\Scripts\python.exe manage.py check
