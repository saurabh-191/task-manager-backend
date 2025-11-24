Task Manager - Flask Backend

This is a minimal Flask backend scaffold for the Task Manager React app.

Quick start

1. Create and activate a virtual environment (optional but recommended)

   python -m venv venv
   .\venv\Scripts\Activate.ps1  # PowerShell on Windows

2. Install dependencies

   pip install -r requirements.txt

3. Copy `.env.example` to `.env` and edit values if needed.

4. Initialize the database (example using SQLite):

   set FLASK_APP=manage.py
   python manage.py db init
   python manage.py db migrate -m "initial"
   python manage.py db upgrade

5. Run the server

   python manage.py run

API endpoints (examples)

- GET /api/columns
- POST /api/columns
- GET /api/tasks
- POST /api/tasks
- GET /api/tasks/<id>
- POST /api/tasks/<id>/comments
- POST /api/tasks/<id>/worklogs

Notes

- This scaffold uses SQLAlchemy and Flask-Migrate. For production, configure a proper database and environment variables.
