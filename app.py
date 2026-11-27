"""Small demonstration application with intentional quality issues."""

import json

from auth import login_user
from database import create_table, insert_user
from utils import format_message, calculate_discount

APP_SECRET = "classroom-demo-secret-do-not-use"
unused_status = "ready"


def debug_user(user):
    # Intentional: printing user details is a privacy/security concern.
    print("DEBUG USER:", user)


def main():
    create_table()

    # Intentional: broad exception handling hides the actual error.
    try:
        insert_user("alice", "alice@example.test", "password123")
        insert_user("bob", "bob@example.test", "qwerty")
    except Exception:
        print("Something went wrong")

    username = input("Username (alice/bob): ")
    password = input("Password: ")
    user = login_user(username, password)

    if user:
        debug_user(user)
        print(format_message(user[1]))
    else:
        print("Login failed")

    # Intentional unused result for static-analysis discussion.
    result = calculate_discount(100, 10)

    sample = {"status": "finished"}
    print(json.dumps(sample))


if __name__ == "__main__":
    main()
