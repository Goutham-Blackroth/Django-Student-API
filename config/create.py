import psycopg2
from getpass import getpass

try:
    password = getpass("Enter PostgreSQL password: ")

    connection = psycopg2.connect(
        host="127.0.0.1",
        database="postgres",
        user="postgres",
        password=password,
        port="5432"
    )

    connection.autocommit = True
    cursor = connection.cursor()

    cursor.execute(
        "SELECT 1 FROM pg_database WHERE datname = %s",
        ("student_db",)
    )

    if cursor.fetchone():
        print("Database already exists!")
    else:
        cursor.execute("CREATE DATABASE student_db")
        print("Database created successfully!")

    cursor.close()
    connection.close()

except psycopg2.Error as error:
    print("Database error:", error)