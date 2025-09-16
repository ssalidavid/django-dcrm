#how to install Mysql, Django and create vitual env on your computer
# ................................................
#python -m venv virt "for creating vitual env"
# ------------------------------------------------
#pip install django
#https://dev.mysql.com/downloads/installer/
#pip install mysql
#pip install mysql-connector
#pip install mysql-connector-python
#......................................


#how to create django project
#..................................
#django-admin startproject prjt name
#python manage.py startapp app name
#..................................

import mysql.connector
#pwd: coda@123
dataBase = mysql.connector.connect(
	host = 'localhost',
	user = 'root',
	password = 'coda@123'
)

#prepare cursor object
cursorObject = dataBase.cursor()

#create a database
cursorObject.execute("CREATE DATABASE dcrmdb");

# print("Date Base created succussfully!");