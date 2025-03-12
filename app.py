"""
ClientPulse AI - Sales Intelligence & Customer Health Platform
AI-powered client sentiment analysis and lead scoring
"""

import streamlit as st
from datetime import datetime, timedelta
import random

st.set_page_config(
    page_title="ClientPulse AI",
    page_icon="📊",
    layout="wide"
)

# Sample data
CLIENTS = [
    {"name": "Acme Corp", "health": 92, "sentiment": "positive", "revenue": 125000, "risk": "low"},
    {"name": "TechStart Inc", "health": 34, "sentiment": "negative", "revenue": 85000, "risk": "high"},
    {"name": "GlobalTech", "health": 88, "sentiment": "positive", "revenue": 340000, "risk": "low"},
    {"name": "Innovate LLC", "health": 65, "sentiment": "neutral", "revenue": 52000, "risk": "medium"},
    {"name": "DataFlow Co", "health": 71, "sentiment": "neutral", "revenue": 98000, "risk": "medium"},
    {"name": "CloudNine", "health": 85, "sentiment": "positive", "revenue": 175000, "risk": "low"},
]

COMMUNICATIONS = [
    {"type": "email", "client": "Acme Corp", "preview": "Really impressed with the demo...", "sentiment": "positive"},
    {"type": "call", "client": "TechStart Inc", "preview": "Third issue this week...", "sentiment": "negative"},
    {"type": "ticket", "client": "GlobalTech", "preview": "Budget approved for Q2", "sentiment": "positive"},
    {"type": "slack", "client": "Innovate LLC", "preview": "Question about pricing...", "sentiment": "neutral"},
]

def main():
    st.title("📊 ClientPulse AI")
    st.subheader("Sales Intelligence & Customer Health Platform")

    # Top metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Clients", len(CLIENTS))
    with col2:
        at_risk = len([c for c in CLIENTS if c["risk"] == "high"])
        st.metric("At Risk", at_risk, delta="-1", delta_color="inverse")
    with col3:
        hot_leads = len([c for c in CLIENTS if c["sentiment"] == "positive"])
        st.metric("Hot Leads", hot_leads, delta="+2")
    with col4:
        avg_health = sum(c["health"] for c in CLIENTS) // len(CLIENTS)
        st.metric("Avg Health Score", f"{avg_health}%")

    st.divider()

    # Two column layout
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("📬 Live Communications Feed")
        for comm in COMMUNICATIONS:
            sentiment_color = "green" if comm["sentiment"] == "positive" else "red" if comm["sentiment"] == "negative" else "orange"
            icon = "📧" if comm["type"] == "email" else "📞" if comm["type"] == "call" else "🎫" if comm["type"] == "ticket" else "💬"
            st.markdown(f"""
            <div style="padding: 10px; border-radius: 8px; border: 1px solid #333; margin-bottom: 8px;">
                <span>{icon}</span>
                <strong>{comm['client']}</strong>
                <span style="color: {sentiment_color};">●</span>
                <br/>
                <small style="color: #888;">{comm['preview']}</small>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        st.subheader("⚠️ Action Items")
        st.warning("Call TechStart - sentiment dropping")
        st.success("Send proposal to Acme Corp")
        st.info("Follow up with Innovate LLC")

    st.divider()

    # Client health table
    st.subheader("👥 Client Health Overview")
    for client in sorted(CLIENTS, key=lambda x: x["health"], reverse=True):
        col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
        with col1:
            st.write(f"**{client['name']}**")
        with col2:
            color = "green" if client["health"] > 70 else "orange" if client["health"] > 40 else "red"
            st.markdown(f"<span style='color:{color};'>●</span> {client['health']}%", unsafe_allow_html=True)
        with col3:
            st.write(f"${client['revenue']:,}")
        with col4:
            st.write(client["risk"].upper())

if __name__ == "__main__":
    main()
