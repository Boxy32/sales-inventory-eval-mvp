## Sales & Inventory Mini MVP (Eval 1)

Minimal Django project for your first evaluation: landing page, signup, login, and dashboard with charts.

### Folder location

On your current machine this mini project lives in:

- `C:\My Projects\sales-and-inventory-management\eval_mvp\`

Everything needed to run the mini app is inside that folder.

### How to run (on any laptop)

1. **Clone the repo from GitHub** (after you push it, see steps below), then:

```bash
cd eval_mvp
python -m venv venv
venv\Scripts\activate        # On Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8001
```

2. **Use it in the browser**

- Signup: `http://127.0.0.1:8001/signup/`
- Login: `http://127.0.0.1:8001/login/`
- Dashboard: `http://127.0.0.1:8001/dashboard/`

### What to say in your evaluation description

- Tech stack: *Django 5.1, SQLite, Bootstrap 5, Chart.js*.
- Features implemented in Eval 1:
  - Project setup and configuration.
  - User signup and login using Django auth.
  - Dashboard UI with cards and charts (dummy data for now).
  - Basic navigation (sidebar + navbar) matching the final design.


