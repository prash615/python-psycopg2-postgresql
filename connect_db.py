import psycopg2


conn = psycopg2.connect(dbname="postgres",
                           user="postgres",
                           password="6646",
                           host="localhost", 
                           port=5433
                           )
conn.close()
print("Database connected successfully")