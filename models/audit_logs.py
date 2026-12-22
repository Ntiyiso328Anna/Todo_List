"""Record of security events in MongoDB."""
import logging
from datetime import datetime, timezone

from pymongo.errors import PyMongoError

from config.db_config import get_collections

logger = logging.getLogger(__name__)


def log_event(action, user_id=None, **details):
    """Record an event, e.g. log_event("list_deleted", user_id, list_id=list_id).

    Never pass passwords, tokens or item text. If logging fails, the user's
    action still goes ahead.
    """
    try:
        get_collections()["audit_logs"].insert_one({
            "action": action,
            "user_id": user_id,
            "details": details,
            "created_at": datetime.now(timezone.utc),
        })
    except PyMongoError:
        logger.exception("Could not write audit log for %s", action)
