from services.db import get_db

def check_email_in_db(email):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT Email FROM info WHERE Email=%s", (email,))
    result = cursor.fetchone()
    cursor.close()
    db.close()
    return result


def insert_user(name, email, password, gender):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO info (Name, Email, Password, Gender, is_verified) VALUES (%s,%s,%s,%s,FALSE)",
        (name, email, password, gender)
    )
    db.commit()
    cursor.close()
    db.close()


def get_user_by_email(email):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT Name, Password, is_verified FROM info WHERE Email=%s",
        (email,)
    )
    user = cursor.fetchone()
    cursor.close()
    db.close()
    return user


def verify_user(email):
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE info SET is_verified=TRUE WHERE Email=%s",
        (email,)
    )
    db.commit()
    cursor.close()
    db.close()


def get_user_name(email):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT Name FROM info WHERE Email=%s", (email,))
    user = cursor.fetchone()
    cursor.close()
    db.close()
    return user
