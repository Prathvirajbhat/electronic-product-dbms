import pyodbc

def get_db_connection():
    try:
        conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=LAPTOP-CETR6Q06\\SQLEXPRESS;"
    "DATABASE=epdms1;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)
        return conn
    except Exception as e:
        print(f"❌ Database Connection Error: {e}")
        return None

# Test connection
if __name__ == "__main__":
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT 1")  # Simple query to check connection
        print("✅ Query executed successfully!")
        conn.close()
