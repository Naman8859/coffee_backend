import mysql.connector
from mysql.connector import pooling

connection_pool = pooling.MySQLConnectionPool(
    pool_name="mypool",
    pool_size=10,
    host="localhost",
    user="root",
    password="rootroot",
    database="flaskdb"
)

def get_db():
    return connection_pool.get_connection()

