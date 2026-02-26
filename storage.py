from datetime import datetime, timedelta
import hashlib

user_history = {}
recent_hashes = set()
audit_logs = []

COOLDOWN_LIMIT = 3
COOLDOWN_WINDOW_MINUTES = 1


def generate_hash(event):
    if event.dedupe_key:
        return event.dedupe_key
    raw = f"{event.user_id}-{event.event_type}-{event.message}"
    return hashlib.md5(raw.encode()).hexdigest()


def is_duplicate(event_hash):
    return event_hash in recent_hashes


def add_hash(event_hash):
    recent_hashes.add(event_hash)


def is_user_in_cooldown(user_id):
    now = datetime.utcnow()
    window = now - timedelta(minutes=COOLDOWN_WINDOW_MINUTES)

    if user_id not in user_history:
        return False

    recent = [t for t in user_history[user_id] if t > window]
    user_history[user_id] = recent

    return len(recent) >= COOLDOWN_LIMIT


def record_notification(user_id):
    user_history.setdefault(user_id, []).append(datetime.utcnow())


def log_decision(event, decision, reason):
    audit_logs.append({
        "user_id": event.user_id,
        "event_type": event.event_type,
        "decision": decision,
        "reason": reason,
        "time": datetime.utcnow()
    })


def get_audit_logs():
    return audit_logs