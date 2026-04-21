Here’s a **clean, professional, and human-friendly README** you can directly paste into your GitHub repo 👇

---

# 🏥 Hospital Management System (HMS)

A full-stack **Hospital Management System** built using **React (TypeScript)** for the frontend and **Django** for the backend.
This project allows users (patients/admins) to register, log in, view available slots, and book appointments seamlessly.

---

## 🚀 Features

### 👤 Authentication

* User Signup & Login
* Session-based authentication (no JWT)
* Secure cookie handling

### 📅 Appointment Management

* View available slots
* Book appointment slots
* Real-time slot updates

### 🧑‍⚕️ Role Support

* Patient
* Doctor (extendable)
* Admin (future scope)

### 🎨 Frontend UI

* Built with **Material UI**
* Responsive and modern design
* Loading spinners & clean UX

---

## 🛠️ Tech Stack

### Frontend

* React + TypeScript
* Material UI
* Fetch API (with credentials)

### Backend

* Django
* Django Authentication System
* SQLite (for development)

---

## 📁 Project Structure

```
HMS/
│
├── backend (Django)
│   ├── accounts/
│   ├── doctors/
│   ├── bookings/
│   ├── hms/
│   └── manage.py
│
├── frontend (React)
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── api/
│   │   └── App.tsx
│   └── package.json
│
└── README.md
```

---

## ⚙️ Setup Instructions

### 🔹 1. Clone the Repository

```
git clone https://github.com/your-username/hms.git
cd hms
```

---

### 🔹 2. Backend Setup (Django)

```
cd backend
python -m venv venv
venv\Scripts\activate   (Windows)

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Backend will run at:
👉 `http://127.0.0.1:8000`

---

### 🔹 3. Frontend Setup (React)

```
cd frontend
npm install
npm start
```

Frontend will run at:
👉 `http://localhost:3000`

---

## 🔗 API Endpoints

| Endpoint            | Method | Description        |
| ------------------- | ------ | ------------------ |
| `/signup/`          | POST   | Register new user  |
| `/login/`           | POST   | Login user         |
| `/current-user/`    | GET    | Get logged-in user |
| `/available-slots/` | GET    | View slots         |
| `/book/<id>/`       | POST   | Book slot          |

---

## 🔐 Authentication Flow (Important)

This project uses **session + cookies authentication**:

1. User logs in → Django creates session
2. Browser stores `sessionid` cookie
3. Future requests send cookie automatically
4. Backend verifies session

👉 Make sure:

* `credentials: "include"` is used in frontend
* Cookies are enabled in browser

---

## 🧪 How to Test

1. Open frontend
2. Signup a new user
3. Login
4. Check:

   * Slots are visible
   * Booking works
5. Open DevTools → Application → Cookies
   👉 Ensure `sessionid` is present

---

## ⚠️ Common Issues & Fixes

### ❌ Login works but user not logged in

✔ Check if `sessionid` cookie exists
✔ Ensure `credentials: "include"` in fetch

---

### ❌ 401 Unauthorized on `/current-user/`

✔ Session not stored → cookie issue
✔ Check CORS & CSRF settings

---

### ❌ 400 Bad Request on signup

✔ Missing fields in request
✔ Backend validation failed

---

## 🌟 Future Improvements

* Google Calendar Integration 📅
* Admin Dashboard
* Doctor Panel
* Notifications (Email/SMS)
* Payment Integration 💳
* Deployment (AWS / Vercel / Render)

---

## 🤝 Contributing

Feel free to fork this repo and improve it!
Pull requests are always welcome.

---

## 📌 Author

**Abhishek Gupta**

---

## ⭐ Support

If you found this helpful, give it a ⭐ on GitHub!
