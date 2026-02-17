# Authentication System Setup Guide

## Prerequisites
- MySQL Server installed and running
- Python 3.7+
- pip package manager

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Database

Copy `.env.example` to `.env` and update with your MySQL credentials:

```bash
cp .env.example .env
```

Edit `.env` file:
```
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ai_tools_db
DB_USER=root
DB_PASSWORD=your_mysql_password

SECRET_KEY=your-secret-key-here
```

### 3. Initialize Database

Run the database initialization script:

```bash
python dbconfig/db_init.py
```

This will:
- Create the `ai_tools_db` database (if it doesn't exist)
- Create the `users` table with proper schema
- Set up indexes for better performance

### 4. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## First Time Usage

1. Navigate to `http://localhost:5000` - you'll be redirected to the login page
2. Click "Create Account" to register
3. Fill in your details:
   - Username (minimum 3 characters)
   - Email address
   - Password (minimum 6 characters)
   - Confirm password
4. After registration, you'll be automatically logged in

## Features

### Authentication
- ✅ User Registration with validation
- ✅ User Login with session management
- ✅ Password hashing for security
- ✅ Protected routes (requires login)
- ✅ User profile display in sidebar
- ✅ Logout functionality

### Database
- ✅ MySQL integration with PyMySQL
- ✅ Users table with proper schema
- ✅ Prepared statements (SQL injection protection)
- ✅ Last login tracking

### Security
- ✅ Password hashing using Werkzeug
- ✅ Session management
- ✅ Login required decorator for protected routes
- ✅ Input validation on both client and server side

## Troubleshooting

### Database Connection Issues

If you see "Database connection failed", check:
1. MySQL server is running
2. Credentials in `.env` are correct
3. MySQL user has proper permissions

### Module Import Errors

If you see import errors for `dbconfig`:
```bash
# Make sure you're in the project root directory
cd d:/jack_sparrow/ai-tools
python app.py
```

### Port Already in Use

If port 5000 is already in use, modify `app.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change port number
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL DEFAULT NULL,
    INDEX idx_email (email),
    INDEX idx_username (username)
);
```

## Next Steps

After setting up authentication, you can:
- Access all AI tools features (Image Search, Generate, Sketch, etc.)
- Your session will persist for 24 hours
- User data is securely stored in MySQL database
