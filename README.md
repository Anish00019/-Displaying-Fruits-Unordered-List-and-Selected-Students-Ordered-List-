# Program 13: Fruits and Selected Students

Django lab program displaying fruits in an unordered list and selected students in an ordered list. The view, app URL, and template retain the lab manual code.

## Run

```bash
python -m pip install -r requirements.txt
python manage.py runserver
```

Open http://127.0.0.1:8000/fruits-students/ (the home page also redirects there).

## Files

- `fruits_app/views.py` — lab view and sample data.
- `fruits_app/urls.py` — lab URL route.
- `fruits_app/templates/fruits_students.html` — lab template.
- `fruits_app/__init__.py` — app package marker.
- `config/` — minimal Django settings, project URLs, and package marker.
- `manage.py` — command-line entry point required to run Django.
- `requirements.txt` — Django dependency.
- `.gitignore` — keeps generated Python files and local environments out of Git.

Only the essential runtime setup is included; no unused models, admin files, migrations, or tests scaffold. Settings are for local lab use, not production deployment.
