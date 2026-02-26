from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime, timedelta
from typing import Optional
import hashlib

app = FastAPI()

# -----------------------
# In-memory stores (demo purpose)
# -----------------------

user_history = {}       # user_id -> list of recent timestamps
recent_hashes = set()   # dedupe tracking
audit_logs = []         # decision logs


# -----------------------
# Request Model
# -----------------------

class NotificationEvent(BaseModel):
    user_id: str
    event_type: str
    message: str
    priority_hint: Optional[str] = None
    timestamp: datetime
    expires_at: Optional[datetime] = None


# -----------------------
# Helper Functions
# -----------------------

def generate_hash(event: NotificationEvent):
    raw = f"{event.user_id}-{event.event_type}-{event.message}"
    return hashlib.md5(raw.encode()).hexdigest()


def is_duplicate(event_hash):
    return event_hash in recent_hashes


def is_user_in_cooldown(user_id):
    now = datetime.utcnow()
    window = now - timedelta(minutes=1)

    if user_id not in user_history:
        return False

    recent = [t for t in user_history[user_id] if t > window]
    user_history[user_id] = recent

    return len(recent) >= 3  # max 3 notifications per minute


def record_notification(user_id):
    now = datetime.utcnow()
    user_history.setdefault(user_id, []).append(now)


def log_decision(event, decision, reason):
    audit_logs.append({
        "user_id": event.user_id,
        "event_type": event.event_type,
        "decision": decision,
        "reason": reason,
        "time": datetime.utcnow()
    })


# -----------------------
# Routes
# -----------------------

@app.get("/")
def home():
    return {"message": "Advanced Notification Engine Running"}


@app.post("/evaluate")
def evaluate(event: NotificationEvent):

    # 1️⃣ Check expiry
    if event.expires_at and event.expires_at < datetime.utcnow():
        decision = "Never"
        reason = "Notification expired"
        log_decision(event, decision, reason)
        return {"decision": decision, "reason": reason}

    # 2️⃣ Duplicate detection
    event_hash = generate_hash(event)
    if is_duplicate(event_hash):
        decision = "Never"
        reason = "Duplicate notification"
        log_decision(event, decision, reason)
        return {"decision": decision, "reason": reason}

    # 3️⃣ Alert fatigue check
    if is_user_in_cooldown(event.user_id):
        decision = "Later"
        reason = "User in cooldown (too many notifications)"
        log_decision(event, decision, reason)
        return {"decision": decision, "reason": reason}

    # 4️⃣ Priority rules
    if event.priority_hint == "high":
        decision = "Now"
        reason = "High priority event"
    elif "promo" in event.event_type.lower():
        decision = "Never"
        reason = "Promotional event suppressed"
    else:
        decision = "Later"
        reason = "Default scheduling"

    # 5️⃣ Record successful notification
    recent_hashes.add(event_hash)
    record_notification(event.user_id)
    log_decision(event, decision, reason)

    return {
        "decision": decision,
        "reason": reason,
        "evaluated_at": datetime.utcnow()
    }


@app.get("/audit")
def get_audit_logs():
    return audit_logs