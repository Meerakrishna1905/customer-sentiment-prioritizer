import pytest
from backend.app.main import prioritize

# Test cases for the prioritize function
@pytest.mark.parametrize(
    "sentiment, intensity, customer_tier, urgency, text, expected_priority",
    [
        # Critical priority: Negative sentiment, critical keyword, and high-value customer
        (
            "negative",
            -0.8,
            "premium",
            "high",
            "The app is crashing constantly.",
            "Critical",
        ),
        # High priority: Negative sentiment
        ("negative", -0.5, "free", "low", "I don't like the new update.", "High"),
        # Medium priority: Neutral sentiment and high-value customer
        ("neutral", 0.1, "premium", "low", "How do I use the new feature?", "Medium"),
        # Low priority: Positive sentiment
        ("positive", 0.9, "free", "low", "This app is great!", "Low"),
    ],
)
def test_prioritize(
    sentiment,
    intensity,
    customer_tier,
    urgency,
    text,
    expected_priority,
):
    priority, reasons = prioritize(sentiment, intensity, customer_tier, urgency, text)
    assert priority == expected_priority
