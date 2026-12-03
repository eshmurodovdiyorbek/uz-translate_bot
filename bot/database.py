import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )
    return connection

def creat_tables():
    conn = get_connection()
    try:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            telegram_id BIGINT UNIQUE NOT NULL,
            username VARCHAR(100),
            first_name VARCHAR(100),
            last_name VARCHAR(100),
            interface_language VARCHAR(5),
            target_language VARCHAR(5),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def translate_tables():
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS translations(
        id SERIAL PRIMARY KEY,
        telegram_id BIGINT UNIQUE NOT NULL REFERENCES users(telegram_id),
        source_text VARCHAR(100),
        target_language VARCHAR(5),
        translated_text TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        conn.commit()
    finally:
        cursor.close()
        conn.close()

def add_user(telegram_id, username=None,first_name=None,last_name=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()

        cursor.execute("""
                  INSERT INTO users (
                      telegram_id,
                      username,
                      first_name,
                      last_name
                  )
                  VALUES (%s, %s, %s, %s)

                  ON CONFLICT (telegram_id)
                  DO UPDATE SET
                      username = EXCLUDED.username,
                      first_name = EXCLUDED.first_name,
                      last_name = EXCLUDED.last_name

                  RETURNING id
              """, (
            telegram_id,
            username,
            first_name,
            last_name
        ))
        user_id = cursor.fetchone()[0]
        conn.commit()

        return user_id
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    translate_tables()
    print("Tables created")