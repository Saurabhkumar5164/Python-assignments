import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="$@Urabh1546",  
    database="company"
)

cursor = conn.cursor()

cursor.callproc("GetEmployeeBySalary", [50000])

for result in cursor.stored_results():
    rows = result.fetchall()

    print("Employees with salary >= 50000\n")

    for row in rows:
        print(row)

cursor.close()
conn.close()