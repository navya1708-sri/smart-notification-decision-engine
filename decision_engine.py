from datetime import datetime
from app.storage import (
    generate_hash,
    is_duplicate,
    add_hash,
    is_user_in_cooldown,
    record_notification,
    log_decision
)


def evaluate_notification(event):

    # Expiry Check
    if event.expires_at and event.expires_at < datetime.utcnow():
        decision = "Never"
        reason = "Notification expired"
        log_decision(event, decision, reason)
        return decision, reason

    event_hash = generate_hash(event)

    # Duplicate Check
    if is_duplicate(event_hash):
        decision = "Never"
        reason = "Duplicate notification"
        log_decision(event, decision, reason)
        return decision, reason

    # Cooldown Check
    if is_user_in_cooldown(event.user_id):
        decision = "Later"
        reason = "User in cooldown (alert fatigue control)"
        log_decision(event, decision, reason)
        return decision, reason

    # Priority Rules
    if event.priority_hint == "high":
        decision = "Now"
        reason = "High priority event"
    elif "promo" in event.event_type.lower():
        decision = "Never"
        reason = "Promotional event suppressed"
    else:
        decision = "Later"
        reason = "Default scheduling"

    add_hash(event_hash)
    record_notification(event.user_id)
    log_decision(event, decision, reason)

    return decision, reason