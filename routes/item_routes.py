from flask import Blueprint
from controllers.item_controller import *

item_bp = Blueprint("item", __name__)
item_bp.route("/item-name")(item_list)
item_bp.route("/item-view/<int:item_id>")(item_view)
