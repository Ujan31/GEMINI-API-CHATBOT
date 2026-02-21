import os
import json
import streamlit as st
import google.generativeai as genai

# -----------------------------
# Load API Key from config.json
# -----------------------------

GEMINI_API_KEY = "AIzaSyA0GPSTdjbf9UOV1_8PMpaD1IwPDiP39Z4"

genai.configure(api_key=GEMINI_API_KEY)

# -----------------------------
# Initialize Model
# -----------------------------
model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------------
# Streamlit Page Config
# -----------------------------
st.set_page_config(
    page_title="Gemini AI Chat",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 GEMINI AI ChatBot")

# -----------------------------
# Initialize Chat History
# -----------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -----------------------------
# Display Chat History
# -----------------------------
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# User Input
# -----------------------------
user_prompt = st.chat_input("Ask Gemini...")

if user_prompt:
    # Show user message
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append(
        {"role": "user", "content": user_prompt}
    )

    # Convert chat history into Gemini format
    gemini_history = []
    for msg in st.session_state.chat_history:
        role = "user" if msg["role"] == "user" else "model"
        gemini_history.append(
            {"role": role, "parts": [msg["content"]]}
        )

    try:
        response = model.generate_content(gemini_history)
        assistant_response = response.text

    except Exception as e:
        assistant_response = f"Error: {str(e)}"

    # Save assistant response
    st.session_state.chat_history.append(
        {"role": "assistant", "content": assistant_response}
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(assistant_response)