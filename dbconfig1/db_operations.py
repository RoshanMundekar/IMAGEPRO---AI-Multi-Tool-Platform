"""
Database Operations Module
CRUD operations for user management
"""
import pymysql
from datetime import datetime
import logging
from dbconfig1.db_config import get_db_connection, close_connection

logger = logging.getLogger(__name__)

def create_user(username, email, password_hash):
    """
    Create a new user in the database
    
    Args:
        username (str): Username
        email (str): Email address
        password_hash (str): Hashed password
        
    Returns:
        int: User ID if successful, None otherwise
    """
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        with connection.cursor() as cursor:
            query = """
            INSERT INTO users (username, email, password_hash, created_at)
            VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query, (username, email, password_hash, datetime.now()))
            connection.commit()
            user_id = cursor.lastrowid
            logger.info(f"User created successfully: {username} (ID: {user_id})")
            return user_id
            
    except pymysql.IntegrityError as e:
        logger.error(f"Integrity error creating user: {e}")
        connection.rollback()
        return None
        
    except pymysql.Error as e:
        logger.error(f"Error creating user: {e}")
        connection.rollback()
        return None
        
    finally:
        close_connection(connection)

def get_user_by_email(email):
    """
    Retrieve user by email address
    
    Args:
        email (str): Email address
        
    Returns:
        dict: User data if found, None otherwise
    """
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        with connection.cursor() as cursor:
            query = "SELECT * FROM users WHERE email = %s"
            cursor.execute(query, (email,))
            user = cursor.fetchone()
            return user
            
    except pymysql.Error as e:
        logger.error(f"Error fetching user by email: {e}")
        return None
        
    finally:
        close_connection(connection)

def get_user_by_username(username):
    """
    Retrieve user by username
    
    Args:
        username (str): Username
        
    Returns:
        dict: User data if found, None otherwise
    """
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        with connection.cursor() as cursor:
            query = "SELECT * FROM users WHERE username = %s"
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            return user
            
    except pymysql.Error as e:
        logger.error(f"Error fetching user by username: {e}")
        return None
        
    finally:
        close_connection(connection)

def get_user_by_id(user_id):
    """
    Retrieve user by ID
    
    Args:
        user_id (int): User ID
        
    Returns:
        dict: User data if found, None otherwise
    """
    connection = get_db_connection()
    if not connection:
        return None
    
    try:
        with connection.cursor() as cursor:
            query = "SELECT * FROM users WHERE id = %s"
            cursor.execute(query, (user_id,))
            user = cursor.fetchone()
            return user
            
    except pymysql.Error as e:
        logger.error(f"Error fetching user by ID: {e}")
        return None
        
    finally:
        close_connection(connection)

def update_last_login(user_id):
    """
    Update user's last login timestamp
    
    Args:
        user_id (int): User ID
        
    Returns:
        bool: True if successful, False otherwise
    """
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        with connection.cursor() as cursor:
            query = "UPDATE users SET last_login = %s WHERE id = %s"
            cursor.execute(query, (datetime.now(), user_id))
            connection.commit()
            logger.info(f"Updated last login for user ID: {user_id}")
            return True
            
    except pymysql.Error as e:
        logger.error(f"Error updating last login: {e}")
        connection.rollback()
        return False
        
    finally:
        close_connection(connection)

def check_email_exists(email):
    """
    Check if email already exists in database
    
    Args:
        email (str): Email address
        
    Returns:
        bool: True if exists, False otherwise
    """
    user = get_user_by_email(email)
    return user is not None

def check_username_exists(username):
    """
    Check if username already exists in database
    
    Args:
        username (str): Username
        
    Returns:
        bool: True if exists, False otherwise
    """
    user = get_user_by_username(username)
    return user is not None
