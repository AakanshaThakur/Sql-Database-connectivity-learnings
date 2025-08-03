import mysql.connector as MyConection

mydb = MyConection.connect(host="localhost", user="root",password="Ak@2025Db!",database="FirstDatabase")
db_cursor=mydb.cursor()
db_cursor.execute("create table Emp2(Rollno int,Ename varchar(20))")
db_cursor.execute("show tables")
for i in db_cursor:
    print(i)
# print(db_cursor)