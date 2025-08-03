import mysql.connector as MyConnector

mydb = MyConnector.connect(host="localhost", user="root",password="Ak@2025Db!",database="FirstDatabase")
db_cursor = mydb.cursor()
db_cursor.execute("select * from Emp")
for db_data in db_cursor.fetchall():
    print(db_data);
# db_select = db_cursor.fetchall()
# print(db_select)