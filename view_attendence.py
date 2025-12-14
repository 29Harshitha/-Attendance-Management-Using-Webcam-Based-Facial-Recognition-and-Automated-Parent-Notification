import mysql.connector
from config import DB_HOST, DB_USER, DB_PASSWORD, DB_NAME

# Connect to DB
conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASSWORD,
    database=DB_NAME
)
cursor = conn.cursor()

# Fetch all attendance records
cursor.execute("SELECT * FROM attendance ORDER BY date DESC")
rows = cursor.fetchall()

print("\n--- Attendance Records ---")
print("ID | USN | Date | Status")
print("-----------------------------")
for row in rows:
    print(row)

cursor.close()
conn.close()
