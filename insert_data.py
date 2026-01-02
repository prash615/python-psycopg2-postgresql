import psycopg2


conn = psycopg2.connect(dbname="postgres", user="postgres", password="6646", host="localhost", port=5433)

cursor = conn.cursor()
cursor.execute(""" INSERT INTO employee(Name,ID,Age) VALUES('Prash',01,24);""")
print("DATA Added successfully")
   
conn.commit()
conn.close()

