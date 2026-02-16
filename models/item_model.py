from services.db import get_db

def get_all_items():
    db = get_db()
    cursor = db.cursor(dictionary = True)

    cursor.execute(

        """
        SELECT i.id, i.name, i.price, MIN(img.image_url) AS image from items i LEFT JOIN item_images img ON i.id = img.item_id GROUP BY i.id
"""
    )
    items = cursor.fetchall()
    cursor.close()
    db.close()
    return items
def get_item(item_id):
    db = get_db()
    cursor = db.cursor(dictionary = True)

    cursor.execute(
        """
        SELECT id, name, description, short_description, price FROM items WHERE id = %s
        """, (item_id,)
    )
    item = cursor.fetchone()
    cursor.close()
    db.close()
    return item

def get_item_images(item_id):
    db = get_db()
    cursor = db.cursor(dictionary = True)
    
    cursor.execute("""
    SELECT image_url FROM item_images WHERE item_id = %s
""", (item_id,))
    
    images = cursor.fetchall()
    cursor.close()
    db.close()
    return images