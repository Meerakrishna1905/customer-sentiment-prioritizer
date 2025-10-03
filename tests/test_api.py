from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_analyze_feedback():
    # Test case with a critical issue
    response = client.post(
        "/feedback",
        json={
            "source": "website",
            "customer_tier": "premium",
            "text": "The app keeps crashing and it is not working for checkout",
            "urgency": "high",
            "product_area": "checkout",
        },
    )
    assert response.status_code == 200
    assert response.json()["priority"] == "Critical"
