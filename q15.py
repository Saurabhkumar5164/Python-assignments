import mysql.connector
import time

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="$@Urabh1546",
    database="company"
)

cursor = conn.cursor()

# Drop index if it already exists
try:
    cursor.execute("DROP INDEX idx_salary ON employee")
    conn.commit()
except:
    pass

# Query Before Index
start = time.perf_counter()

cursor.execute("SELECT * FROM employee WHERE salary = 50000")
cursor.fetchall()

end = time.perf_counter()

print("Before Index :", end - start, "seconds")

# Create Index
cursor.execute("CREATE INDEX idx_salary ON employee(salary)")
conn.commit()

# Query After Index
start = time.perf_counter()

cursor.execute("SELECT * FROM employee WHERE salary = 50000")
cursor.fetchall()

end = time.perf_counter()

print("After Index  :", end - start, "seconds")

cursor.close()
conn.close()