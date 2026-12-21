import streamlit as st
from pymongo import MongoClient
import certifi

@st.cache_resource
def get_db():
    # Streamlit Cloud: Settings -> Secrets
    # Local: .streamlit/secrets.toml
    MONGO_URI = st.secrets["MONGO_URI"]
    client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
    db = client["todo_app"]  # DB name
    return db

def get_collections():
    db = get_db()
    return {
        "users": db["users"],
        "sessions": db["sessions"],
        "lists": db["lists"],
        "items": db["items"],
        "audit_logs": db["audit_logs"],
        "rate_limits": db["rate_limits"]
    }