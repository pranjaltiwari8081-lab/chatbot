import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()
genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))
st.title("Chat with AI made by Pranjal Tiwari")
if "chat" not in st.session_state:
    st.session_state.chat = []
for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
user = st.chat_input("Type your message...")

if user:
    st.session_state.chat.append({"role": "user", "content": user})
    with st.chat_message("user"):
        st.markdown(user)
    with st.chat_message("assistant"):
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")  
            response = model.generate_content(user)
            answer = response.text
            st.session_state.chat.append({"role": "assistant", "content": answer})
            st.markdown(answer)
        except Exception as e:
            st.error(f"Error: {e}")
