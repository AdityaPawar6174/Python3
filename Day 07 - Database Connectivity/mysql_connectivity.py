# mysql connectivity

import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="Aditya@123",
    database="test",
    cursorclass=pymysql.cursors.DictCursor,
)

try:
    with connection.cursor() as cursor:
        create_query = """CREATE TABLE IF NOT EXISTS employees(
        id INT AUTO_INCREMENT PRIMARY KEY, 
        name VARCHAR(20),
        department VARCHAR(100)
        );"""
        cursor.execute(create_query)

        insert_query = "INSERT INTO employees (name, department) VALUES (%s, %s);"
        employees = [
            ("John Doe", "HR"),
            ("Jane Smith", "Finance"),
            ("Mike Johnson", "IT"),
        ]
        cursor.executemany(insert_query, employees)
        connection.commit()

        select_query = "SELECT * FROM employees;"
        cursor.execute(select_query)
        results = cursor.fetchall()
        for row in results:
            print(row)

finally:
    connection.close()
