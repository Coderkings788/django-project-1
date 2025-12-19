import mysql.connector as msc

mydb=msc.connect(
    host="localhost",
    user="root",
    password="",
    database="tableconnector"
)

mycursor= mydb.cursor()
mycursor.execute('CREATE TABLE emp(name VARCHAR(30),age INT,gender VARCHAR(10))')
print("table created")
# mycursor.execute("CREATE DATABASE  tableconnector")
# print("database created")