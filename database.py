"""SQLite data access examples. Contains intentional SQL injection flaws."""

import sqlite3

DATABASE = "demo.db"


def create_table():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            password TEXT
        )
        """
    )
    connection.commit()
    connection.close()


def insert_user(username, email, password):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Intentionally unsafe: values are interpolated into SQL.
    query = (
        "INSERT INTO users (username, email, password) "
        "VALUES ('%s', '%s', '%s')" % (username, email, password)
    )
    cursor.execute(query)
    connection.commit()
    connection.close()


def get_user(username):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Intentionally unsafe: input is concatenated into SQL.
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    connection.close()
    return user
