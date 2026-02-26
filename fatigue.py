user_notification_counts = {}

MAX_PER_HOUR = 5


def is_fatigued(user_id):
    count = user_notification_counts.get(user_id, 0)
    return count >= MAX_PER_HOUR


def increment_count(user_id):
    user_notification_counts[user_id] = user_notification_counts.get(user_id, 0) + 1