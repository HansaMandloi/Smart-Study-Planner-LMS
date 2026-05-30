import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",   
    database="studyplanner"
)

if conn.is_connected():
    print("MySQL Connected Successfully!")