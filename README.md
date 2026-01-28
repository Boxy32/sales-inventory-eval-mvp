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




