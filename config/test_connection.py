
import psycopg2
from getpass import getpass

try:
    connection = psycopg2.connect(
        host="127.0.0.1",
        port=5432,
        database="postgres",
        user="postgres",
        password=getpass("PostgreSQL password: "),
        connect_timeout=5
    )

    print("PostgreSQL connection successful!")

    cursor = connection.cursor()
    cursor.execute("SELECT version();")
    print(cursor.fetchone())

    cursor.close()
    connection.close()

except Exception as error:
    print("Connection failed:", repr(error))
