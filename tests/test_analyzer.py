"""Unit tests for ClientPulse AI analyzer module."""

import pytest
from src.analyzer import ClientAnalyzer


def test_sentiment_scoring():
    """Test sentiment analysis scoring."""
    analyzer = ClientAnalyzer()
    
    positive = analyzer.analyze_sentiment("Great meeting, excited to proceed!")
    assert positive > 0.5
    
    negative = analyzer.analyze_sentiment("Disappointed with the timeline.")
    assert negative < 0.5


def test_engagement_calculation():
    """Test engagement score calculation."""
    analyzer = ClientAnalyzer()
    
    interactions = [
        {"type": "email", "response_time": 2},
        {"type": "meeting", "duration": 45},
        {"type": "call", "duration": 15}
    ]
    
    score = analyzer.calculate_engagement(interactions)
    assert 0 <= score <= 100


def test_churn_prediction():
    """Test churn risk prediction."""
    analyzer = ClientAnalyzer()
    
    high_risk = {"last_contact_days": 90, "sentiment_trend": -0.3}
    low_risk = {"last_contact_days": 7, "sentiment_trend": 0.2}
    
    assert analyzer.predict_churn(high_risk) > analyzer.predict_churn(low_risk)
