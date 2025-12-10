# ✅ Django To-Do List Application

A simple and powerful **To-Do List Web Application** built using **Python, Django, HTML, CSS, and MySQL**.  
This project allows users to create, update, and manage daily tasks efficiently with a clean and user-friendly interface.

---

## 🚀 Features

- ✅ Add new tasks
- ✅ Update existing tasks
- ✅ Delete tasks
- ✅ Mark tasks as completed
- ✅ Clean & responsive UI
- ✅ MySQL database integration
- ✅ Secure environment variable handling using `.env`

---

## 🛠 Tech Stack

- **Backend:** Python, Django  
- **Frontend:** HTML, CSS  
- **Database:** MySQL  
- **Tools:** Git, GitHub, VS Code  

---

## 📂 Project Structure

TODOLIST/
│
├── cred/ # App Folder
│ ├── migrations/
│ ├── templates/
│ │ ├── base.html
│ │ ├── students.html
│ │ └── update.html
│ ├── admin.py
│ ├── apps.py
│ ├── forms.py
│ ├── models.py
│ ├── urls.py
│ └── views.py
│
├── todolist/ # Project Folder
│ ├── asgi.py
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── .gitignore
├── manage.py
└── README.md

🔐 Security Notes

✅ .env file is used to hide sensitive database credentials

✅ .env, db.sqlite3, and __pycache__ are properly ignored using .gitignore

❌ Do NOT upload your real MySQL password to GitHub