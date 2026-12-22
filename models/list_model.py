"""To-do lists in MongoDB. Every query includes the owner's user_id."""
from datetime import datetime, timezone

from bson import ObjectId
from bson.errors import InvalidId

from config.db_config import get_collections


def to_object_id(value):
    """Convert an id from the page to an ObjectId, or return None if it is invalid."""
    if value is None:  # ObjectId(None) would create a new id
        return None
    try:
        return ObjectId(value)
    except (InvalidId, TypeError):
        return None


def create_list(user_id, name):
    return get_collections()["lists"].insert_one({
        "user_id": user_id,
        "name": name,
        "created_at": datetime.now(timezone.utc),
    }).inserted_id


def get_lists(user_id):
    """Return this user's lists, oldest first."""
    return list(get_collections()["lists"].find({"user_id": user_id}).sort("_id", 1))


def owns_list(user_id, list_id):
    return get_collections()["lists"].find_one(
        {"_id": to_object_id(list_id), "user_id": user_id}
    ) is not None


def rename_list(user_id, list_id, name):
    """Return False if this user has no such list."""
    result = get_collections()["lists"].update_one(
        {"_id": to_object_id(list_id), "user_id": user_id},
        {"$set": {"name": name}},
    )
    return result.matched_count == 1


def delete_list(user_id, list_id):
    """Delete a list and its items. Return False if this user has no such list."""
    list_id = to_object_id(list_id)
    collections = get_collections()
    result = collections["lists"].delete_one({"_id": list_id, "user_id": user_id})
    if result.deleted_count == 0:
        return False
    collections["items"].delete_many({"list_id": list_id, "user_id": user_id})
    return True
