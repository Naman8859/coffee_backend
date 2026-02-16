from flask import jsonify
from models.item_model import *

BASE =  "http://192.168.92.145:8000/static/"

def item_list():
    items = get_all_items()
    for i in items:
        if i["image"]:
            i["image"] = BASE + i["image"]
    return jsonify({"items": items})


def item_view(item_id):
    item = get_item(item_id)  # from items table
    if not item:
        return jsonify({

            "status":"error",
            "message":"Item not found"
        }), 404
    
    images = get_item_images(item_id)
    return jsonify({
        "status": "ok",
        "id": item["id"],
        "name": item["name"],
        "short_description": item["short_description"],
        "description": item["description"],
        "price": item["price"],
        "images": [BASE + img["image_url"] for img in images]
    })


