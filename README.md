# 🌧️ Rain Prediction Django Project

This project is a **Django-based rain prediction system**.  
It allows users to **sign up, log in, and request rain predictions** by providing **latitude, longitude, and date**.  
Each prediction request is saved in the database and tied to the user.  
Admins can view/manage all requests in the **Django Admin Panel**.

---

## 🚀 Features
- User authentication (Signup/Login/Logout)
- Submit rain prediction requests
- Save and view prediction history
- Django REST Framework APIs
- Admin panel with user requests inline

---

## 📦 Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/RajaJamal913/rainproject.git
cd rainproj

### Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

### Run migrations
### pip install -r requirement.txt

### python manage.py runserver

