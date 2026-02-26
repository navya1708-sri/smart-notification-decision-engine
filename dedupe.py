import hashlib
from datetime import datetime, timedelta

recent_hashes = {}

TTL_SECONDS = 60  # 1 minute window


def generate_hash(event):
    raw = event.user_id + event.message + event.event_type
    return hashlib.sha256(raw.encode()).hexdigest()


def is_duplicate(event):
    event_hash = generate_hash(event)
    now = datetime.utcnow()

    # Clean old entries
    expired = []
    for h, ts in recent_hashes.items():
        if (now - ts).seconds > TTL_SECONDS:
            expired.append(h)

    for h in expired:
        del recent_hashes[h]

    if event_hash in recent_hashes:
        return True

    recent_hashes[event_hash] = now
    return False