"""
Configuration for the Customer Sentiment Prioritizer.
"""

# Keywords that indicate a critical issue
KEYWORDS_CRITICAL = [
    "bug",
    "crash",
    "not working",
    "broken",
    "error",
    "fail",
    "failing",
    "down",
    "data loss",
]

# Customer tiers considered high-value
HIGH_VALUE_TIERS = [
    "premium",
    "enterprise",
    "gold",
    "platinum",
    "priority",
    "vip",
]

# Urgency levels that are considered high
HIGH_URGENCY = [
    "critical",
    "high",
    "urgent",
    "p1",
    "sev1",
]

# Urgency levels that are considered medium
MEDIUM_URGENCY = [
    "medium",
]
