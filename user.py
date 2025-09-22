# connection

import mysql.connector
from user1 import info

try:
    conn=mysql.connector.connect(**info)
    print('connection sucessful')
except:
    print('Not able to connect')

cursor=conn.cursor() 


#-------------------------------
#To create Database

query="create database if not exists Batch_54R" #sql query
cursor.execute(query) #executes that query using execute method in cursor
# or

def createDataBase():
    try:
        query="create database if not exists Batch_54R"
        cursor.execute(query)
        print('data base created')
    except:
        print('something went wrong')

createDataBase()


#----------------------------------
cursor.execute("use Batch_54R")  #Using Database Batch_54R


#--------------------------------------
#Creating Table

# create_table="""create table students (id int auto_increment primary key,
#             name varchar(50),gmail varchar(50),joining_date date)"""

# cursor.execute(create_table)


#----------------------------
#insert single record

# %s,%s==> Placeholders==>  To show data dynamically

# def insertRecords(data):
#     try:
#         insertquery="""insert into students(name,gmail,joining_date)
#         values(%s,%s,%s)"""
#         cursor.execute(insertquery,data)
#         print('Insertion completed')
#     except:
#         print('something went wrong')

# insertRecords(('amruth','amruthdundigalla15@gmail.com','2025-06-17'))  
# insertRecords(('sai','saidundigalla15@gmail.com','2025-07-17'))  


# insert multiple Records

# def insertManyRecords(data):
#     try:
#         insertquery=""" insert into students(name,gmail,joining_date)
#                     values(%s,%s,%s) """
#         cursor.executemany(insertquery,data)
#         print('insertion completed')
#     except:
#         print('something went wrong')
# insertManyRecords([('ashok','ashokdundigalla1974@gmail.com','2025-04-20'),
#                   ('mohan','mohansai@gmail.com','2025-01-29'),
#                   ('ravindra','ravindra@gmail.com','2025-10-6'),
#                   ('sathvik','sathvik@gmail.com','2025-03-15')])


#---------------------------------
#to see the records

def getRecords():
    try:
        query='select * from students'
        cursor.execute(query)
        results=cursor.fetchall()     #to get records we use FETCHALL 
        
        for x in results:
            print(x)
    except:
        print('something went wrong')
getRecords()


# by Using WHERE clause want the names which starts witl "amruth"

def getRecordsByName(name):
    try:
        query='select * from students where name=%s'
        cursor.execute(query,(name,))  #to get the results using where HERE we need to give ","
        results=cursor.fetchall()
        print(results)
        for x in results:
            print(x)
    except:
        print('something went wrong')
getRecordsByName('amruth')


#---------------------------------------------------------------------
    

    

 






conn.commit() #To Save the changes
cursor.close() #To close the cursor
conn.close()   #To close the connection
    