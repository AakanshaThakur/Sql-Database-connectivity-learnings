import mysql.connector as MyConnector

mydb = MyConnector.connect(host="localhost", user="root",password="Ak@2025Db!",database="FirstDatabase")
db_cursor=mydb.cursor()
db_insert="insert into Emp(Rollno, Ename) values(%s,%s)"
db_list=[(14,"Arpita"),(25,"Karan"),(9,"Veer"),(24,"Nikhil")]
db_cursor.executemany(db_insert, db_list)
# db_cursor.execute("insert into Emp(Rollno, Ename) values(%s,%s)",(11,"Aakansha"))
# db_cursor.execute("insert into Emp(Rollno, Ename) values(%s,%s)",(28,"Radha"))

mydb.commit()
print(db_cursor.rowcount,"Record inserted")