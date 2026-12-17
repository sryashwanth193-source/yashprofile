# Personal Portfolio — Django + SQLite

A responsive personal portfolio website built with Django, SQLite, HTML, CSS and Bootstrap 5. All portfolio content is managed through the private Django admin panel. Visitors can view the portfolio and submit a contact message; only an admin can create or edit portfolio information.

## Features

- Responsive dark portfolio layout using Bootstrap 5.
- Admin-managed profile, profile photo, resume, skills, projects, education, experience, certifications and social links.
- Contact form saves messages to SQLite and displays them in the admin panel.
- SQLite only; no external database service.
- Media uploads for profile and project images.
- No sample personal details are hard-coded. Replace the starter placeholders from Admin.

## Requirements

- Python 3.10 or newer
- Internet connection for installing packages and loading Bootstrap / Google Fonts from CDNs
- Windows, macOS or Linux

## 1. Extract and open the project

Extract `django_portfolio_starter.zip`. Open a terminal in the extracted `django_portfolio_starter` folder (the folder containing `manage.py`).

## 2. Create a virtual environment

### Windows (PowerShell)
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Create the SQLite database
```bash
python manage.py makemigrations portfolio
python manage.py migrate
```

## 5. Create your private admin login
```bash
python manage.py createsuperuser
```
Enter your username, email (optional) and a strong password.

## 6. Run the website locally
```bash
python manage.py runserver
```
Open:
- Portfolio: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/

Log in to Admin and add your content. Start with **Portfolio → Profile**. Upload a profile image and resume, then add Skills, Projects, Experience, Education and Certifications. Contact messages submitted by visitors appear under **Contact messages**.

Stop the local server with `Ctrl+C`.

## Admin content checklist

1. **Profile:** full name, professional title, tagline, profile photo, about text, email, phone, location, availability, GitHub, LinkedIn, personal website and PDF resume.
2. **Skills:** add each skill, choose a category and set proficiency from 0–100.
3. **Projects:** title, description, project image, comma-separated technologies, live URL, source-code URL and featured toggle.
4. **Experience:** role, organization, start/end dates and description.
5. **Education:** qualification, institution, subject, years, grade and details.
6. **Certifications:** certificate name, issuer, issue date and credential URL.

The website shows only information entered in the admin panel. The public site does not provide edit controls.

## 7. Free hosting: PythonAnywhere

PythonAnywhere currently offers a limited free account with one web app, a `your-username.pythonanywhere.com` address, limited CPU and disk, and a one-month expiry/renewal requirement. Confirm current limits before deploying. SQLite is used by this project, and its database file must remain in your account's persistent project directory.

### A. Create the free account
1. Visit https://www.pythonanywhere.com/
2. Create a free Beginner account and verify your email.
3. Open the **Consoles** tab and start a **Bash** console.

### B. Upload the project
1. On your computer, extract the ZIP.
2. In PythonAnywhere, open **Files** and upload the project files, or upload the ZIP and extract it in a Bash console.
3. Keep the project in `/home/YOUR_USERNAME/django_portfolio_starter/`.
4. Replace `YOUR_USERNAME` below with your PythonAnywhere username.

If you upload the ZIP to your home directory:
```bash
cd ~
unzip django_portfolio_starter.zip
```

### C. Create the virtual environment
Choose a Python version offered in the PythonAnywhere Web tab (Python 3.10+ recommended for this requirements file):
```bash
cd ~/django_portfolio_starter
python3.10 -m venv ~/.virtualenvs/portfolio-env
source ~/.virtualenvs/portfolio-env/bin/activate
pip install -r requirements.txt
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```
If Python 3.10 is not available in your account, use an available Python 3.11 or 3.12 executable consistently for both virtual environment creation and the Web app configuration.

### D. Create the web app
1. Open the **Web** tab → **Add a new web app**.
2. Select your free `YOUR_USERNAME.pythonanywhere.com` domain.
3. Choose **Manual configuration** (not the Django quickstart).
4. Select the same Python version used for the virtual environment.

### E. Configure the WSGI file
In the Web tab, click the WSGI configuration file link. Replace its contents with the following, changing the username and path:

```python
import os
import sys

project_home = "/home/YOUR_USERNAME/django_portfolio_starter"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ["DJANGO_SETTINGS_MODULE"] = "portfolio_project.settings"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "YOUR_USERNAME.pythonanywhere.com"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

### F. Set the virtualenv and static/media files
In the Web tab:
- **Virtualenv:** `/home/YOUR_USERNAME/.virtualenvs/portfolio-env`
- **Static files mapping:** URL `/static/` → directory `/home/YOUR_USERNAME/django_portfolio_starter/staticfiles`
- **Media files mapping:** URL `/media/` → directory `/home/YOUR_USERNAME/django_portfolio_starter/media`

Click **Reload**.

### G. Add your portfolio content
Open `https://YOUR_USERNAME.pythonanywhere.com/admin/`, sign in with the superuser created above, and add your profile, images, projects and other content.

### H. Important free-hosting notes
- Free-account limits and renewal rules can change. Check PythonAnywhere's current free-account feature page before relying on the site long-term.
- Keep the SQLite file (`db.sqlite3`) and uploaded `media/` files in your project directory. Download backups regularly.
- Do not delete/recreate the project directory when updating code, or you may lose your database and uploads.
- Do not use Django's development server as the public production server.
- Use a strong admin password. Do not share your admin URL credentials.
- This starter uses SQLite because requested. SQLite is suitable for a small personal portfolio with light traffic; it is not ideal for a busy multi-user site.
- Bootstrap and Google Fonts are loaded from CDNs, so the public site needs internet access to display those assets.

## 8. Updating the deployed site

Upload changed source files, then in a PythonAnywhere Bash console:
```bash
cd ~/django_portfolio_starter
source ~/.virtualenvs/portfolio-env/bin/activate
python manage.py migrate
python manage.py collectstatic --noinput
```
Then click **Reload** in the PythonAnywhere Web tab.

## 9. Back up your data

Before making major changes, download copies of:
- `db.sqlite3`
- the complete `media/` folder

These contain your admin-managed portfolio content and uploaded photos/resume.

## Troubleshooting

- **No CSS:** confirm the `/static/` mapping points to `staticfiles`, run `collectstatic`, then reload.
- **Images missing on hosting:** confirm `/media/` maps to the `media` folder and that uploads exist there.
- **DisallowedHost error:** set `DJANGO_ALLOWED_HOSTS` to your exact `YOUR_USERNAME.pythonanywhere.com` hostname in the WSGI file.
- **Admin login fails:** confirm you created a superuser in the same virtual environment and database used by the web app.
- **Changes do not appear:** click Reload in the Web tab and check the error log.

## Project structure

```text
django_portfolio_starter/
├── manage.py
├── requirements.txt
├── README.md
├── portfolio_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── portfolio/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   └── views.py
├── templates/
│   ├── base.html
│   └── portfolio/home.html
├── static/css/style.css
└── media/                 # created when you upload images/files
```

## Useful official references

- Django installation: https://docs.djangoproject.com/en/5.2/topics/install/
- Django deployment checklist: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/
- PythonAnywhere free account features: https://help.pythonanywhere.com/pages/FreeAccountsFeatures/
- PythonAnywhere web app basics: https://help.pythonanywhere.com/pages/WebAppBasics/
