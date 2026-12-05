
import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH, override=True)


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )


def create_tables():
    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    telegram_id BIGINT UNIQUE NOT NULL,
                    username VARCHAR(100),
                    first_name VARCHAR(100),
                    last_name VARCHAR(100),
                    interface_language VARCHAR(5) NOT NULL,
                    target_language VARCHAR(5),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS translations (
                    id SERIAL PRIMARY KEY,
                    telegram_id BIGINT NOT NULL
                        REFERENCES users(telegram_id) ON DELETE CASCADE,
                    source_text TEXT NOT NULL,
                    target_language VARCHAR(5) NOT NULL,
                    translated_text TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

        conn.commit()

    finally:
        conn.close()


def get_user(telegram_id):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT telegram_id, username, first_name,
                       last_name, interface_language, target_language
                FROM users
                WHERE telegram_id = %s
            """, (telegram_id,))

            row = cursor.fetchone()

            if not row:
                return None

            return {
                "telegram_id": row[0],
                "username": row[1],
                "first_name": row[2],
                "last_name": row[3],
                "interface_language": row[4],
                "target_language": row[5]
            }

    finally:
        conn.close()


def add_user(
    telegram_id,
    username=None,
    first_name=None,
    last_name=None,
    interface_language="1"
):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO users (
                    telegram_id,
                    username,
                    first_name,
                    last_name,
                    interface_language
                )
                VALUES (%s, %s, %s, %s, %s)

                ON CONFLICT (telegram_id)
                DO UPDATE SET
                    username = EXCLUDED.username,
                    first_name = EXCLUDED.first_name,
                    last_name = EXCLUDED.last_name,
                    interface_language = EXCLUDED.interface_language

                RETURNING id
            """, (
                telegram_id,
                username,
                first_name,
                last_name,
                str(interface_language)
            ))

            user_id = cursor.fetchone()[0]
            conn.commit()

            return user_id

    finally:
        conn.close()


def update_interface_language(telegram_id, interface_language):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE users
                SET interface_language = %s
                WHERE telegram_id = %s
            """, (str(interface_language), telegram_id))

        conn.commit()

    finally:
        conn.close()


def update_target_language(telegram_id, target_language):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE users
                SET target_language = %s
                WHERE telegram_id = %s
            """, (target_language, telegram_id))

        conn.commit()

    finally:
        conn.close()


def save_translation(
    telegram_id,
    source_text,
    target_language,
    translated_text
):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO translations (
                    telegram_id,
                    source_text,
                    target_language,
                    translated_text
                )
                VALUES (%s, %s, %s, %s)
            """, (
                telegram_id,
                source_text,
                target_language,
                translated_text
            ))

        conn.commit()

    finally:
        conn.close()


def get_translation_history(telegram_id, limit=10):
    conn = get_connection()

    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                SELECT source_text, target_language,
                       translated_text, created_at
                FROM translations
                WHERE telegram_id = %s
                ORDER BY created_at DESC
                LIMIT %s
            """, (telegram_id, limit))

            return cursor.fetchall()

    finally:
        conn.close()


if __name__ == "__main__":
    create_tables()
    print("Database tables created successfully.")
