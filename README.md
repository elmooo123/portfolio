
# ELMO.DEV — Django Portfolio

A cyberpunk/tech-vibe portfolio built with Django.

## 🚀 Quick Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py migrate

# 3. Collect static files (for production)
python manage.py collectstatic

# 4. Start the server
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

## 📁 Project Structure

```
portfolio/
├── manage.py
├── requirements.txt
├── portfolio/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   └── wsgi.py
├── static/
│   ├── css/style.css
│   └── js/main.js
└── templates/
    └── portfolio/
        ├── base.html
        ├── home.html
        ├── about.html
        ├── projects.html
        └── contact.html
```

## 🎨 Pages

- **/** — Hero landing page
- **/about/** — Bio, skills, education
- **/projects/** — Project showcase
- **/contact/** — Contact form + info

## ✏️ Customization

Edit `portfolio/views.py` to update content (projects, skills, etc.).
