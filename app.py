import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

INCIDENTS = {
    "Database Timeout": {
        "team": "Database Team",
        "services": ["Payment API", "Order Service"],
        "resolutions": [
            "Increase DB Pool Size",
            "Restart Database Service"
        ]
    },

    "VPN Authentication Failure": {
        "team": "Network Team",
        "services": ["VPN Gateway"],
        "resolutions": [
            "Reset VPN Credentials"
        ]
    },

    "Mailbox Sync Failure": {
        "team": "Messaging Team",
        "services": ["Email Service"],
        "resolutions": [
            "Restart Exchange Connector"
        ]
    },

    "Redis Connection Failure": {
        "team": "Backend Team",
        "services": ["Order Service"],
        "resolutions": [
            "Restart Redis"
        ]
    },

    "API Latency Spike": {
        "team": "DevOps Team",
        "services": ["User Management API"],
        "resolutions": [
            "Scale API Pods"
        ]
    }
}

st.title("AI-Powered IT Incident Assistant")

issue = st.text_area(
    "Describe the problem",
    height=150
)

if st.button("Analyze"):
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
Classify this IT issue into ONE of the following:

Database Timeout
VPN Authentication Failure
Mailbox Sync Failure
Redis Connection Failure
API Latency Spike

Issue:
{issue}

Return ONLY the incident name.
"""
)

    incident = response.text.strip()
    

    st.subheader("Detected Incident")
    st.success(incident)

    if incident in INCIDENTS:

        data = INCIDENTS[incident]

        st.subheader("Assigned Team")
        st.write(data["team"])

        st.subheader("Affected Services")
        for service in data["services"]:
            st.write(service)

        st.subheader("Suggested Resolutions")
        for resolution in data["resolutions"]:
            st.write(resolution)

    else:
        st.error(f"Unknown incident returned by AI: {incident}")

import streamlit.components.v1 as components     
st.subheader("Knowledge Graph")

with open("graph.html", "r", encoding="utf-8") as f:
    graph_html = f.read()

components.html(
    graph_html,
    height=750,
    scrolling=True
)   