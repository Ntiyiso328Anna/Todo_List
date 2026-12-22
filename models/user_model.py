"""Users in MongoDB. The session functions live in session_model.py."""
from datetime import datetime, timezone

import streamlit as st

from config.db_config import get_collections
from models.session_model import create_session, get_session, revoke_session  # noqa: F401

_WITHOUT_HASH = {"password_hash": 0}


@st.cache_resource
def _ensure_unique_emails():
    """Let MongoDB reject duplicates, even for two sign-ups at the same moment."""
    get_collections()["users"].create_index("email", unique=True)


def create_user(email, name, password_hash):
    """Insert a user and return the id. Raises DuplicateKeyError if the email is taken."""
    _ensure_unique_emails()
    return get_collections()["users"].insert_one({
        "email": email,
        "name": name,
        "password_hash": password_hash,
        "created_at": datetime.now(timezone.utc),
    }).inserted_id


def get_user_by_email(email):
    """Return the user without the password hash, or None."""
    return get_collections()["users"].find_one({"email": email}, _WITHOUT_HASH)


def get_user_by_id(user_id):
    """Return the user without the password hash, or None."""
    return get_collections()["users"].find_one({"_id": user_id}, _WITHOUT_HASH)


def get_password_hash(email):
    """For checking a login only. Returns None if there is no such user."""
    user = get_collections()["users"].find_one({"email": email}, {"password_hash": 1})
    return user["password_hash"] if user else None
