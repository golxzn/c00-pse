'''
Database - an organized collection of data
SQL - Structured Query Language, which is used for managing data in relational
      databases

Relational DBs store data in tables

DDL - Data Definition Language
DML - Data Manipulation Data

> SELECT name,id FROM Students WHERE Gender='non-binary'
'''


import mysql.connector

from mysql.connector.abstracts import MySQLCursorAbstract

DB = mysql.connector.connect(
	host='localhost',
	user='test_app',
	password='test_app_pass',
	database='test_db'
)
cursor: MySQLCursorAbstract = DB.cursor()

# It fails if the database already exists
# cursor.execute('CREATE DATABASE test_db')

# It fails if the table is already exists
cursor.execute('''
CREATE TABLE Customers (
	id      INT           AUTO_INCREMENT PRIMARY KEY,
	name    VARCHAR(255),
	address VARCHAR(255)
)
''')

