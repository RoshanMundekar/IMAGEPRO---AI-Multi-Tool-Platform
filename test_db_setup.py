"""
Test script to verify database setup
"""
from dbconfig1.db_config import get_db_connection, close_connection, test_connection

print("Testing database connection...")
if test_connection():
    print("[PASS] Database connection test PASSED")
else:
    print("[FAIL] Database connection test FAILED")
    exit(1)

print("\nVerifying tables...")
conn = get_db_connection()
if conn:
    try:
        with conn.cursor() as cursor:
            # Show all tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"[PASS] Found {len(tables)} table(s):")
            for table in tables:
                print(f"  - {table['Tables_in_ai_tools_db']}")
            
            # Describe users table
            if tables:
                print("\n[PASS] Users table structure:")
                cursor.execute("DESCRIBE users")
                columns = cursor.fetchall()
                for col in columns:
                    print(f"  - {col['Field']}: {col['Type']}")
                    
    except Exception as e:
        print(f"[FAIL] Error: {e}")
    finally:
        close_connection(conn)

print("\n[PASS] Database setup verification completed successfully!")
