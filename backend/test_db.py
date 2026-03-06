import pyodbc

try:
    conn = pyodbc.connect(
        "DRIVER={SQL Server};"
        "SERVER=LAPTOP-CETR6Q06\\SQLEXPRESS;"
        "DATABASE=epdms1;"  # Ensure this database exists
        "Trusted_Connection=yes;"
    )
    print("✅ Connected to SQL Server successfully!")
    conn.close()
except Exception as e:
    print("❌ Error:", e)
