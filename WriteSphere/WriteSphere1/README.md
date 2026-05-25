# WriteSphere - Blogging Platform

python db assment:-

https://dbasmt.pythonanywhere.com/


WriteSphere is a modern, responsive, and robust blogging web application built with Django and Tailwind CSS. It focuses on beautiful UI/UX, seamless interactions, and a fully functional backend system.

## 🚀 Features

- **Modern SaaS UI**: Minimalist design with soft gradients, rounded cards, and responsive layouts.
- **User Authentication**: Custom user model and clean login/register pages.
- **Blog System**: Create, edit, publish, and delete markdown/rich-text style drafts with cover images.
- **Dynamic Dashboard**: Dedicated area for writers to manage their posts.
- **Interactions**: Models for comments, likes, and followers mapped correctly.

## 🛠 Tech Stack

- **Backend**: Python 3.12, Django 6.x
- **Frontend**: Tailwind CSS (CDN), Alpine.js for minimal interactivity
- **Database**: SQLite3 (default, preconfigured for relational setup)

## 📦 Setup & Installation

1. **Activate Virtual Environment**:
   ```bash
   venv\Scripts\activate
   ```
2. **Install Requirements**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. **Setup Sample Data** (Optional):
   Run the development server and visit `http://127.0.0.1:8000/setup-sample-data/` to automatically generate sample categories, test users, and posts.

5. **Run the Server**:
   ```bash
   python manage.py runserver
   ```

## 🎨 Design Highlights

- Base template uses a globally defined glassmorphism UI token (`bg-white/70 backdrop-blur-md`).
- Primary styling depends exclusively on customized Tailwind configuration using `Inter` and `Outfit` typefaces.
- Focus states and transitions provide maximum feedback to users without being overly distracting.
