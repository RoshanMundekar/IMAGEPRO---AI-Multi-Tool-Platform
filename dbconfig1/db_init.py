"""
Database Initialization Script
Creates database and users table if they don't exist
"""
import pymysql
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def create_database():
    """
    Create the database if it doesn't exist
    """
    db_config = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', 3306)),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'charset': 'utf8'  # Explicitly set utf8 to avoid utf8mb4 default
    }
    
    db_name = os.getenv('DB_NAME', 'ai_tools_db')
    
    try:
        # Connect without specifying database
        connection = pymysql.connect(**db_config)
        
        with connection.cursor() as cursor:
            # Create database if not exists with utf8 charset (compatible with older MySQL)
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8 COLLATE utf8_general_ci")
            logger.info(f"Database '{db_name}' created or already exists")
            
        connection.commit()
        connection.close()
        return True
        
    except pymysql.Error as e:
        logger.error(f"Error creating database: {e}")
        return False

def create_users_table():
    """
    Create users table with proper schema
    """
    from dbconfig1.db_config import get_db_connection, close_connection
    
    connection = get_db_connection()
    if not connection:
        logger.error("Failed to connect to database")
        return False
    
    try:
        with connection.cursor() as cursor:
            # Create users table with utf8 charset
            create_table_query = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) NOT NULL UNIQUE,
                email VARCHAR(100) NOT NULL UNIQUE,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP NULL DEFAULT NULL,
                INDEX idx_email (email),
                INDEX idx_username (username)
            ) ENGINE=InnoDB CHARACTER SET utf8 COLLATE utf8_general_ci
            """
            
            cursor.execute(create_table_query)
            logger.info("Users table created or already exists")
            
        connection.commit()
        return True
        
    except pymysql.Error as e:
        logger.error(f"Error creating users table: {e}")
        connection.rollback()
        return False
        
    finally:
        close_connection(connection)

def initialize_database():
    """
    Main function to initialize complete database setup
    """
    logger.info("Starting database initialization...")
    
    # Step 1: Create database
    if not create_database():
        logger.error("Failed to create database. Exiting...")
        return False
    
    # Step 2: Create users table
    if not create_users_table():
        logger.error("Failed to create users table. Exiting...")
        return False
    
    logger.info("Database initialization completed successfully!")
    return True

if __name__ == "__main__":
    initialize_database()
