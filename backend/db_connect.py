import pyodbc

# Define the connection
conn = pyodbc.connect(
   r"DRIVER={SQL Server};"
   r"SERVER=localhost\SQLEXPRESS;"
   r"DATABASE=epdms1;"
   r"Trusted_Connection=yes;" 
)
# Create a cursor
cursor = conn.cursor()

# Test the connection
cursor.execute("SELECT name FROM sys.tables")

print("Connected to SQL Server. Tables in database:")
for table in cursor.fetchall():
    print(table[0])

# Close the connection
conn.close()
