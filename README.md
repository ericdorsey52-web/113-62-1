# Django Accounts App

This repository contains a Django blog application with user authentication and a draft/publish workflow for posts. Draft posts are visible only to their author; publishing updates a post's status to "published" and makes it visible to everyone.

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
heroku config:set DJANGO_DEBUG=False DJANGO_SECRET_KEY="<set-a-secret>"
heroku run python manage.py migrate
```

Draft/publish notes

- Create a post using "New Post" while logged in. By default a post is saved as a draft.
- Drafts are visible only to the author when viewing the blog index or detail.
- Publish a draft by opening the post and clicking "Publish" (visible only to the author).

After deploying, replace the placeholder Heroku URL above with your real URL.
"# 113-62-1" 
