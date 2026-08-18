import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="CyberGuard AI",
    page_icon="🔐"
)

st.title("🔐 CyberGuard AI")
st.write("Your Cybersecurity Awareness Assistant")
st.caption("Ask questions about cybersecurity and online safety.")

# Get API key
try:
    api_key = st.secrets["OPENROUTER_API_KEY"]
except Exception:
    st.error("OpenRouter API key was not found.")
    st.stop()

# OpenRouter connection
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    timeout=60.0
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User question
prompt = st.chat_input("Ask a cybersecurity question...")

if prompt:

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("assistant"):

        try:

            response = client.chat.completions.create(
                model="inclusionai/ling-3.0-tiny:free",
                messages=[
                    {
                        "role": "system",
                        "content": """
You are CyberGuard AI, a cybersecurity education assistant.

Your job is to teach cybersecurity in a simple,
clear and beginner-friendly way.

Topics you can explain include:

- Cybersecurity
- Information security
- CIA triad
- Phishing
- Malware
- Ransomware
- Password security
- Password managers
- Multi-factor authentication
- SQL injection
- XSS
- Encryption
- Authentication
- Network security
- Firewalls
- Social engineering
- Privacy
- Safe browsing
- Cybersecurity awareness

Give examples when useful.

For harmful or illegal requests, do not provide
instructions that enable harm. Instead provide
safe, defensive and educational information.
"""
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.error("❌ OpenRouter API error.")
            st.code(str(error))