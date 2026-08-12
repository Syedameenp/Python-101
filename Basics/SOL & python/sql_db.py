import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="57341234",
    database="Student_info_py"
)

print("Connection established successfully")