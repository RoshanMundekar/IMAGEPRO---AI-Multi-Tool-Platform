import pymysql

try:
    conn = pymysql.connect(host='localhost', user='root', password='root')
    cursor = conn.cursor()
    
    # Check MySQL version
    cursor.execute('SELECT VERSION()')
    version = cursor.fetchone()[0]
    print(f"MySQL Version: {version}")
    print("\n" + "="*50 + "\n")
    
    # Check character set variables
    cursor.execute("SHOW VARIABLES LIKE '%character%'")
    print("Character Set Variables:")
    for row in cursor.fetchall():
        print(f"{row[0]}: {row[1]}")
    
    print("\n" + "="*50 + "\n")
    
    # Check collation variables
    cursor.execute("SHOW VARIABLES LIKE '%collation%'")
    print("Collation Variables:")
    for row in cursor.fetchall():
        print(f"{row[0]}: {row[1]}")
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print(f"Error: {e}")
