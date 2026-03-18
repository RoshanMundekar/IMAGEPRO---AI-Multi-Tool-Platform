"""
Database Configuration Module
Handles MySQL database connection using PyMySQL
"""
import pymysql
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Database configuration from environment variables
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'port': int(os.getenv('DB_PORT', 3306)),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', ''),
    'database': os.getenv('DB_NAME', 'ai_tools_db'),
    'charset': 'utf8',
    'cursorclass': pymysql.cursors.DictCursor,
    'autocommit': False
}

# def get_db_connection():
#     """
#     Create and return a database connection
    
#     Returns:
#         pymysql.Connection: Database connection object
#         None: If connection fails
#     """
#     try:
#         connection = pymysql.connect(**DB_CONFIG)
#         logging.info("Database connection established successfully")
#         return connection
#     except pymysql.Error as e:
#         logging.error(f"Database connection failed: {e}")
#         return None


def get_db_connection():
    connection = pymysql.connect(
        host="localhost", 
        user="root", 
        password="root", 
        database="ai_tools_db",
        charset="utf8",
        cursorclass=pymysql.cursors.DictCursor  # Return dictionaries instead of tuples
    )
    return connection
        

def test_connection():
    """
    Test database connection
    
    Returns:
        bool: True if connection successful, False otherwise
    """
    conn = get_db_connection()
    if conn:
        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                logging.info("Database connection test successful")
                return True
        except Exception as e:
            logging.error(f"Database connection test failed: {e}")
            return False
        finally:
            conn.close()
    return False

def close_connection(connection):
    """
    Safely close database connection
    
    Args:
        connection: Database connection to close
    """
    if connection:
        try:
            connection.close()
            logging.info("Database connection closed")
        except Exception as e:
            logging.error(f"Error closing database connection: {e}")
