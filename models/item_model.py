"""To-do items in MongoDB. Every query includes the owner's user_id."""
from datetime import datetime, timezone

from config.db_config import get_collections
from models.list_model import owns_list, to_object_id


def create_item(user_id, list_id, text):
    """Return the new item's id, or None if this user has no such list."""
    if not owns_list(user_id, list_id):
        return None
    return get_collections()["items"].insert_one({
        "user_id": user_id,
        "list_id": to_object_id(list_id),
        "text": text,
        "done": False,
        "created_at": datetime.now(timezone.utc),
    }).inserted_id


def get_items(user_id, list_id):
    """Return the items of one list: open items first, then done items."""
    return list(get_collections()["items"].find(
        {"list_id": to_object_id(list_id), "user_id": user_id}
    ).sort([("done", 1), ("_id", 1)]))


def count_open_items(user_id):
    """Return {list_id: number of open items} for this user."""
    rows = get_collections()["items"].aggregate([
        {"$match": {"user_id": user_id, "done": False}},
        {"$group": {"_id": "$list_id", "count": {"$sum": 1}}},
    ])
    return {row["_id"]: row["count"] for row in rows}


def update_item_text(user_id, item_id, text):
    return _update_item(user_id, item_id, {"text": text})


def set_item_done(user_id, item_id, done):
    return _update_item(user_id, item_id, {"done": done})


def delete_item(user_id, item_id):
    """Return False if this user has no such item."""
    result = get_collections()["items"].delete_one(
        {"_id": to_object_id(item_id), "user_id": user_id}
    )
    return result.deleted_count == 1


def _update_item(user_id, item_id, changes):
    """Return False if this user has no such item."""
    result = get_collections()["items"].update_one(
        {"_id": to_object_id(item_id), "user_id": user_id}, {"$set": changes}
    )
    return result.matched_count == 1
