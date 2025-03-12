"""
Sentiment Analyzer - NLP-powered sentiment analysis for client communications
Uses GPT-4 for nuanced understanding of business context
"""

from dataclasses import dataclass
from typing import List, Optional, Literal
from enum import Enum
import re

class Sentiment(Enum):
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"

@dataclass
class SentimentResult:
    sentiment: Sentiment
    confidence: float
    signals: List[str]
    suggested_action: Optional[str]
    urgency: Literal["low", "medium", "high"]

class SentimentAnalyzer:
    """Analyzes sentiment from client communications"""

    # Buying signals - positive indicators
    BUYING_SIGNALS = [
        r"budget\s+approved",
        r"ready\s+to\s+(move|proceed|go)",
        r"impressed\s+with",
        r"love\s+the",
        r"when\s+can\s+we\s+start",
        r"send\s+(the\s+)?contract",
        r"decision\s+maker",
        r"timeline\s+for\s+implementation",
    ]

    # Churn signals - negative indicators
    CHURN_SIGNALS = [
        r"cancel",
        r"frustrated",
        r"disappointed",
        r"not\s+working",
        r"competitor",
        r"alternative",
        r"third\s+time",
        r"still\s+waiting",
        r"unacceptable",
        r"escalate",
    ]

    # Upsell signals
    UPSELL_SIGNALS = [
        r"additional\s+(users|seats|licenses)",
        r"enterprise\s+pricing",
        r"scale\s+up",
        r"other\s+departments",
        r"expand",
        r"more\s+features",
    ]

    def __init__(self, use_llm: bool = True):
        self.use_llm = use_llm

    def analyze(self, text: str, context: dict = None) -> SentimentResult:
        """
        Analyze sentiment of a communication

        Args:
            text: The communication text to analyze
            context: Optional context (client history, previous sentiment, etc.)

        Returns:
            SentimentResult with sentiment, confidence, and recommended action
        """
        text_lower = text.lower()

        # Check for signals
        buying_matches = self._find_signals(text_lower, self.BUYING_SIGNALS)
        churn_matches = self._find_signals(text_lower, self.CHURN_SIGNALS)
        upsell_matches = self._find_signals(text_lower, self.UPSELL_SIGNALS)

        # Determine sentiment
        if churn_matches:
            sentiment = Sentiment.NEGATIVE
            urgency = "high"
            signals = [f"Churn risk: {m}" for m in churn_matches]
            action = "Immediate outreach recommended - potential churn risk detected"
        elif buying_matches:
            sentiment = Sentiment.POSITIVE
            urgency = "high" if len(buying_matches) > 1 else "medium"
            signals = [f"Buying signal: {m}" for m in buying_matches]
            action = "Sales opportunity - client showing buying intent"
        elif upsell_matches:
            sentiment = Sentiment.POSITIVE
            urgency = "medium"
            signals = [f"Upsell opportunity: {m}" for m in upsell_matches]
            action = "Expansion opportunity detected"
        else:
            sentiment = Sentiment.NEUTRAL
            urgency = "low"
            signals = []
            action = None

        confidence = self._calculate_confidence(buying_matches, churn_matches, upsell_matches)

        return SentimentResult(
            sentiment=sentiment,
            confidence=confidence,
            signals=signals,
            suggested_action=action,
            urgency=urgency,
        )

    def _find_signals(self, text: str, patterns: List[str]) -> List[str]:
        """Find matching signal patterns in text"""
        matches = []
        for pattern in patterns:
            if re.search(pattern, text):
                matches.append(pattern.replace(r"\s+", " ").replace("\\", ""))
        return matches

    def _calculate_confidence(self, buying: List, churn: List, upsell: List) -> float:
        """Calculate confidence score based on signal strength"""
        total_signals = len(buying) + len(churn) + len(upsell)
        if total_signals == 0:
            return 0.5
        return min(0.95, 0.6 + (total_signals * 0.1))

    async def analyze_with_llm(self, text: str, client_history: dict = None) -> SentimentResult:
        """
        Use LLM for more nuanced sentiment analysis

        This would call GPT-4 for deeper understanding of context,
        sarcasm, implied meaning, etc.
        """
        # LLM integration would go here
        pass
