import mysql.connector as MyConection

mydb= MyConection.connect(host="localhost",
                    user = "root",
                    password = "Ak@2025Db!",
                    database= "FirstDatabase")
db_cursor=mydb.cursor()
db_cursor.execute("create database FirstDatabase")

print("Database Created!!");