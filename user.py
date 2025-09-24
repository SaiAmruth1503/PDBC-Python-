# connection

import mysql.connector
from user1 import info

try:
    conn=mysql.connector.connect(**info)
    print('connection sucessful')
except:
    print('Not able to connect')

cursor=conn.cursor() 


#-------------------------------------------------------------------------------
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

# createDataBase()


#-------------------------------------------------------------------------------
cursor.execute("use Batch_54R")  #Using Database Batch_54R


#--------------------------------------------------------------------------------
#Creating Table

# create_table="""create table students (id int auto_increment primary key,
#             name varchar(50),gmail varchar(50),course varchar(50),joining_date date)"""

# cursor.execute(create_table)


#---------------------------------------------------------------------------------
#insert single record

# %s,%s==> Placeholders==>  To show data dynamically

def insertRecords(data):
    try:
        insertquery="""insert into students(name,gmail,course,joining_date)
        values(%s,%s,%s,%s)"""
        cursor.execute(insertquery,data)
        print('Insertion completed')
    except:
        print('something went wrong')

# insertRecords(('amruth','amruthdundigalla15@gmail.com','DFS','2025-06-17'))  
# insertRecords(('sai','saidundigalla15@gmail.com','JFS','2025-07-17'))  
#-----------


# insert multiple Records

def insertManyRecords(data):
    try:
        insertquery=""" insert into students(name,gmail,course,joining_date)
                    values(%s,%s,%s,%s) """
        cursor.executemany(insertquery,data)
        print('insertion completed')
    except:
        print('something went wrong')

# insertManyRecords([('ashok','ashokdundigalla1974@gmail.com','PFS','2025-04-20'),
#                   ('mohan','mohansai@gmail.com','DFS','2025-01-29'),
#                   ('ravindra','ravindra@gmail.com','JFS','2025-10-6'),
#                   ('sathvik','sathvik@gmail.com','PFS','2025-03-15')])


#-----------------------------------------------------------------------------------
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
# getRecords()
#-------


# by Using WHERE clause , If we want the names which starts with "amruth"

def getRecordsByName(name):
    try:
        query='select * from students where name=%s'
        cursor.execute(query,(name,))  #to get the results using where HERE we need to give ","
        results=cursor.fetchall()


        for x in results:
            print(x)
    except:
        print('something went wrong')
# getRecordsByName('amruth')
#-----


#to get the records by limiting

def getlimitedrecords():
    try:
        query='select * from students limit 2'
        cursor.execute(query)   
        results=cursor.fetchall()
   
        for x in results:
            print(x)
    except:
        print('something went wrong')
# getlimitedrecords()
#-----


#getrecordsbyasc

def getrecordsbyasc():
    try:
        query="""select * from students order by name asc"""
        cursor.execute(query)
        result=cursor.fetchall()

        for i in result:
            print(i)
    except Exception as e:
        print("something went wrong",e)
# getrecordsbyasc()
#-----


# #getrecordsnamelike

def getnamelike():
    try:
        query="""SELECT * FROM students WHERE name LIKE 'A%' """
        cursor.execute(query)
        result=cursor.fetchall()

        for i in result:
            print(i)

    except Exception as e:
        print("something went wrong",e)
# getnamelike()


#----------------------------------------------------------------------------------------
# #updatestudentcourse


def updatestudentcourse(data):
    try:
        query="""update students set course=%s where gmail=%s"""
        cursor.execute(query,data)
        print("data updated successfully")

    except Exception as e:
        print("something is wrong",e)
# updatestudentcourse(('Salesforce','amruthdundigalla15@gmail.com'))
#---------


#updatestudentsmulipletables

def updatestudentsmulipletables(data):
    try:
        query="""update students set course=%s, name=%s where gmail=%s"""
        cursor.execute(query,data)
        print("data updated successfully")
    except Exception as e:
        print("something is wrong",e)
# updatestudentsmulipletables(('datascience','mohansaiteja','mohansai@gmail.com'))
#----------


# #updatestudentbyid

def updatestudentsbyid(data):
    try:
        query="""update students set course=%s where id=%s"""
        cursor.execute(query,data)
        print("data updated successfully")
    except Exception as e:
        print("something is wrong",e)
# updatestudentsbyid(('Devops',2))
#------


# #deletebyid

def deletebyid(data):
    try:
        query="""delete from students where id=%s"""
        cursor.execute(query,(data,))
        print("deleted successfully")
    except Exception as e:
        print("something is wrong",e)
# deletebyid(6)
#-------


# #deletebyemail

def deletebyemail(data):
    try:
        query="""delete from students where gmail=%s"""
        cursor.execute(query,(data,))
        print("deleted successfully")
    except Exception as e:
        print("something is wrong",e)
deletebyemail("ashokdundigalla1974@gmail.com")
#-------


#deleteentirerecords

def deleteentirerecords(data):
    try:
        query="""truncate table students"""
        cursor.execute(query)
        print("deleted successfully")
    except Exception as e:
        print("something is wrong",e)
# deleteentirerecords()
#--------


# deleteentiretable

def deleteentiretable():
    try:
        query="""drop table students"""
        cursor.execute(query)
        print("deleted successfully")
    except Exception as e:
        print("something is wrong",e)
deleteentiretable()

    

 










conn.commit() #To Save the changes
cursor.close() #To close the cursor
conn.close()   #To close the connection
    