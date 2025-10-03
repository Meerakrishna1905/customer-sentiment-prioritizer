from typing import Optional, List

from fastapi import FastAPI
from pydantic import BaseModel, Field
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from . import config


app = FastAPI(title="Customer Sentiment Prioritizer API", version="0.1.0")

analyzer = SentimentIntensityAnalyzer()


class Feedback(BaseModel):
    source: str
    customer_tier: str = Field(description="premium|standard|free or similar")
    text: str
    urgency: Optional[str] = Field(default=None, description="low|medium|high|critical")
    product_area: Optional[str] = None
    metadata: Optional[dict] = None


class AnalysisResult(BaseModel):
    sentiment: str
    intensity: float
    priority: str
    reasons: List[str]


def classify_sentiment(text: str) -> tuple[str, float]:
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]
    if compound >= 0.2:
        return "positive", compound
    elif compound <= -0.2:
        return "negative", compound
    else:
        return "neutral", compound


def prioritize(
    sentiment: str,
    intensity: float,
    customer_tier: str,
    urgency: Optional[str],
    text: str,
) -> tuple[str, List[str]]:
    reasons: List[str] = []
    tier = (customer_tier or "").lower()
    urg = (urgency or "").lower()
    txt = text.lower()

    contains_critical_kw = any(kw in txt for kw in config.KEYWORDS_CRITICAL)
    if contains_critical_kw:
        reasons.append("mentions critical keyword")

    if tier in config.HIGH_VALUE_TIERS:
        reasons.append("high-value customer")

    if urg in config.HIGH_URGENCY:
        reasons.append(f"declared urgency: {urg}")

    if sentiment == "negative":
        reasons.append(f"negative sentiment (compound={intensity:.2f})")

    # Prioritization rules
    # Escalate to Critical when critical keywords are present with either high urgency
    # or a high-value customer tier, regardless of sentiment.
    if contains_critical_kw and (urg in config.HIGH_URGENCY or tier in config.HIGH_VALUE_TIERS):
        return "Critical", reasons

    if (
        sentiment == "negative"
        and (contains_critical_kw or urg in config.HIGH_URGENCY)
        and (tier in config.HIGH_VALUE_TIERS or urg in config.HIGH_URGENCY)
    ):
        return "Critical", reasons

    if sentiment == "negative":
        return "High", reasons

    if sentiment == "neutral" and (
        tier in config.HIGH_VALUE_TIERS or urg in config.MEDIUM_URGENCY
    ):
        reasons.append("neutral but important segment/urgency")
        return "Medium", reasons

    if sentiment == "positive":
        return "Low", reasons

    return "Low", reasons


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/feedback", response_model=AnalysisResult)
async def analyze_feedback(item: Feedback) -> AnalysisResult:
    sentiment, intensity = classify_sentiment(item.text)
    priority, reasons = prioritize(sentiment, intensity, item.customer_tier, item.urgency, item.text)
    return AnalysisResult(
        sentiment=sentiment,
        intensity=float(intensity),
        priority=priority,
        reasons=reasons,
    )
