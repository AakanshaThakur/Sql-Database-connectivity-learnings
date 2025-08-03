import mysql.connector as MyConnector

mydb=MyConnector.connect(host="localhost", user="root",password="Ak@2025Db!",database="FirstDatabase")
db_cursor = mydb.cursor()
# db_deleterecord = "delete from Emp where Ename=%s"
# db_value=("Arpita",)
# db_cursor.execute(db_deleterecord,db_value)
db_deletealldata = "truncate table Emp"
db_cursor.execute(db_deletealldata)


mydb.commit()

print(db_cursor.rowcount,"All Record deleted.")