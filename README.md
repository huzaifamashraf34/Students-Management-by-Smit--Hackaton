# Student Management System (Streamlit + OOP)

This project is a simple Student Management System built with Python OOP and Streamlit.

Structure
- `models/` - domain model (`Student`)
- `services/` - storage and manager (CRUD + search)
- `ui/` - Streamlit UI implementation
- `data/students.json` - sample data file
- `main.py` - entrypoint to run the app
- `requirements.txt` - Python dependencies

Setup (Windows PowerShell)

1. Create a virtual environment (recommended):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Run the app with Streamlit:

```powershell
streamlit run main.py
```

Notes
- Data is persisted to `data/students.json` in the project folder.
- The Student model enforces basic validation (name required, age 3-120, GPA 0.0-4.0).
- The UI supports Add, Update, Delete, List, and simple filtering/search.

Next steps / improvements
- Add unit tests for services and model validation.
- Add CSV export/import.
- Add pagination and richer table actions in the UI.
