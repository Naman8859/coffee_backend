from services.db import get_db

def get_refresh_token(email, token):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT id FROM refresh_token WHERE email=%s AND token=%s",
        (email, token)
    )
    row = cursor.fetchone()
    cursor.close()
    db.close()
    return row


def delete_refresh_token(token):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("DELETE FROM refresh_token WHERE token=%s", (token,))
    db.commit()
    cursor.close()
    db.close()


def insert_refresh_token(email, token):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO refresh_token (email, token) VALUES (%s,%s)",
        (email, token)
    )
    db.commit()
    cursor.close()
    db.close()
