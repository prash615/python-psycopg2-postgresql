import psycopg2

conn = psycopg2.connect(dbname="postgres", user="postgres", password="6646", host="localhost", port=5433)

cursor = conn.cursor()
cursor.execute(""" CREATE TABLE employee(Name text, ID int, Age int); """)
print("TABLE create successfully")

conn.commit()
conn.close()
