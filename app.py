import os
import psycopg2
from dotenv import load_dotenv

# Load database URL from .env file
load_dotenv()

# Fetch connection string
db_url = os.getenv("DATABASE_URL")

try:
    # Connect to the cloud SQL database
    conn = psycopg2.connect(db_url)
    cursor = conn.cursor()

    # Create a test table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50) NOT NULL
        );
    """)

    # Insert sample data
    cursor.execute("INSERT INTO users (name) VALUES (%s);", ("Alex",))
    conn.commit()

    # Read data back from the database
    cursor.execute("SELECT * FROM users;")
    records = cursor.fetchall()

    print("Success! Data retrieved from online SQL database:")
    for row in records:
        print(f"ID: {row[0]}, Name: {row[1]}")

    # Close connections
    cursor.close()
    conn.close()

except Exception as e:
    print(f"Error connecting or running query: {e}")
    