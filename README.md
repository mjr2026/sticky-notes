# Sticky Notes

A Django app for creating, viewing, editing and deleting sticky notes.

## Setup
Requires Python 3.12 or newer. From the folder containing `manage.py` and `requirements.txt`:
```bash
python3.14 -m venv myenv
source myenv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

## Running the tests
```bash
python manage.py test notes
```

## Project structure
- `notes/` - the app: models, views, forms, urls, templates, CSS, tests
- `sticky_notes/` - project settings and main urls
- Diagrams (`.drawio` and `.png`) - use case, two sequence diagrams and a class diagram
