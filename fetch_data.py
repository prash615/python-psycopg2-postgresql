import psycopg2

def table():
   conn = psycopg2.connect(dbname="postgres", user="postgres", password="6646", host="localhost", port=5433)
   cursor = conn.cursor()
   cursor.execute(''' CREATE TABLE employees1(Name text, ID int, Age int); ''')
   print("TABLE create successfully")
   conn.commit()
   conn.close()

def data():
   conn = psycopg2.connect(dbname="postgres", user="postgres", password="6646", host="localhost", port=5433)
   cursor = conn.cursor()
   cursor.execute(''' INSERT INTO employees1(Name,ID,Age) VALUES('Prash',101,24);''')
   print("DATA Added successfully")   
   conn.commit()
   conn.close()

def extract():
   conn = psycopg2.connect(dbname="postgres", user="postgres", password="6646", host="localhost", port=5433)
   cursor = conn.cursor()
   cursor.execute(''' SELECT * FROM employees1; ''')
   print(cursor.fetchone())
   conn.close()
   
table()
data()
extract()
