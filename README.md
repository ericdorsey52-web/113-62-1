# Django Accounts App

This repository contains a minimal Django application with user authentication (login and logout) support and is configured for deployment to Heroku.

- GitHub repo: (place your repo here after pushing)
- Heroku app URL: https://your-app-name.herokuapp.com   <!-- Replace this placeholder with your real Heroku URL after deployment -->

Quick start

1. Create a virtualenv and install dependencies:

```powershell
python -m venv venv; .\venv\Scripts\Activate.ps1; pip install -r requirements.txt
```

2. Run migrations and start locally:

```powershell
python manage.py migrate; python manage.py runserver
```

3. To deploy to Heroku (high-level):

```powershell
heroku login
heroku create your-app-name
git push heroku main
heroku run python manage.py migrate
```

After deploying, replace the placeholder Heroku URL above with your real URL.
"# 113-62-1" 
