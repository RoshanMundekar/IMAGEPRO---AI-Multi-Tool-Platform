# Quick Start Guide - Authentication System

## ⚡ Quick Setup (5 minutes)

### 1. Install Dependencies
```bash
pip install pymysql Flask-Session
```

### 2. Create `.env` File
Copy `.env.example` to `.env` and update your MySQL password:
```bash
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ai_tools_db
DB_USER=root
DB_PASSWORD=YOUR_MYSQL_PASSWORD_HERE
SECRET_KEY=change-this-to-random-secret-key
```

### 3. Initialize Database
```bash
python dbconfig/db_init.py
```

You should see:
```
INFO: Database 'ai_tools_db' created or already exists
INFO: Users table created or already exists
INFO: Database initialization completed successfully!
```

### 4. Run Application
```bash
python app.py
```

### 5. Access Application
Open browser: `http://localhost:5000`

You'll be redirected to login page. Click **"Create Account"** to register!

---

## 📋 What You Get

✅ **Complete Authentication System**
- User Registration
- User Login/Logout
- Session Management (24hr sessions)
- Password Hashing (secure)
- Protected Routes

✅ **Premium UI**
- Modern glassmorphism design
- Animated backgrounds
- Password strength indicator
- Flash messages
- Fully responsive

✅ **Database Integration**
- MySQL with PyMySQL
- Users table with proper schema
- SQL injection protection
- Last login tracking

---

## 🎯 First Time Use

1. Go to `http://localhost:5000`
2. Click "Create Account"
3. Enter:
   - Username (min 3 chars)
   - Email
   - Password (min 6 chars)
   - Confirm Password
4. Click "Create Account"
5. You're automatically logged in! 🎉

---

## 🔧 Troubleshooting

**Can't connect to database?**
- Make sure MySQL is running
- Check credentials in `.env` file
- Verify MySQL user has permissions

**Import errors?**
- Make sure you're in project root: `d:/jack_sparrow/ai-tools`
- Run: `pip install -r requirements.txt`

**Port 5000 in use?**
- Change port in `app.py`: `app.run(debug=True, port=5001)`

---

## 📁 Files Created

```
ai-tools/
├── dbconfig/
│   ├── __init__.py          # Package initialization
│   ├── db_config.py         # Database connection
│   ├── db_init.py          # Database initialization
│   └── db_operations.py    # User CRUD operations
├── templates/
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   └── base.html           # Updated with user profile
├── .env.example            # Environment template
├── AUTHENTICATION_SETUP.md # Detailed setup guide
└── requirements.txt        # Updated dependencies
```

---

## 👤 User Profile Features

- User initials display in sidebar
- Username and email shown
- Logout button
- 24-hour session persistence

---

Need more details? Check [AUTHENTICATION_SETUP.md](file:///d:/jack_sparrow/ai-tools/AUTHENTICATION_SETUP.md)
