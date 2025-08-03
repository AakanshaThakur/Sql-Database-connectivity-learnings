import mysql.connector as MyConnector

mydb = MyConnector.connect(host="localhost", user="root",password="Ak@2025Db!",database="FirstDatabase")
db_cursor = mydb.cursor()
db_Updatedata="update FirstDatabase.Emp set rollno=%s where Ename=%s"
db_value=(50,"Aakansha")
db_cursor.execute(db_Updatedata,db_value)
mydb.commit()



print(db_cursor.rowcount,"Data Updated Successfully!")