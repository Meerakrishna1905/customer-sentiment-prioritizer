# Customer Sentiment Prioritizer
[![CI](https://github.com/Meerakrishna1905/customer-sentiment-prioritizer/actions/workflows/ci.yml/badge.svg)](https://github.com/Meerakrishna1905/customer-sentiment-prioritizer/actions/workflows/ci.yml)

A system that collects customer feedback from multiple channels, analyzes sentiment and intensity, and assigns priority to help teams focus on what matters most.

## Key Features
- Data input endpoints (ingest feedback)
- Sentiment analysis using VADER (polarity + intensity)
- Prioritization rules combining sentiment, urgency, customer tier, and context
- Foundation for a future dashboard (charts, filtering, segmentation)

## Tech Stack
- Backend: Python + FastAPI
- Sentiment: VADER (vaderSentiment)

## Getting Started

1. Create and activate a virtual environment (recommended):
   
   macOS/Linux:
   
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   
   Windows (PowerShell):
   
   ```powershell
   python -m venv .venv
   .venv\\Scripts\\Activate.ps1
   ```

2. Install dependencies:
   
   ```bash
   pip install -r requirements.txt
   ```

3. Run the API locally:
   
   ```bash
   uvicorn backend.app.main:app --reload
   ```

4. Try a sample request:
   
   ```bash
   curl -X POST http://127.0.0.1:8000/feedback \
     -H 'Content-Type: application/json' \
     -d '{
       "source": "website",
       "customer_tier": "premium",
       "text": "The app keeps crashing and it is not working for checkout",
       "urgency": "high",
       "product_area": "checkout"
     }'
   ```

## Prioritization Rules (Initial)
- Critical: Negative + (critical keywords or high/critical urgency) + (high-value tier or high urgency)
- High: Negative feedback
- Medium: Neutral feedback from important segments (premium or medium+ urgency)
- Low: Positive feedback or general comments

## Roadmap
- Bulk upload (CSV/Excel) and additional input channels
- Dashboard (React/Next.js) with charts and filtering
- Trending issue detection and topic modeling
- Alerts (email/Slack) for critical feedback
