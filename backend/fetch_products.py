import pyodbc

# Connect to SQL Server
conn = pyodbc.connect(
    r"DRIVER={SQL Server};"
    r"SERVER=localhost\SQLEXPRESS;"
    r"DATABASE=epdms1;"
    r"Trusted_Connection=yes;"
)

cursor = conn.cursor()

# Fetch all products
cursor.execute("SELECT * FROM Products")

# Get column names
columns = [column[0] for column in cursor.description]

# Print column names
print("\t".join(columns))

# Print each row
for row in cursor.fetchall():
    print("\t".join(str(value) for value in row))

# Close connection
conn.close()
