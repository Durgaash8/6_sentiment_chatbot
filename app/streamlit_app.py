import streamlit  as st
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # project root

from src.chatbot import ChatBot

chatbot = ChatBot()

st.set_page_config(page_title="Sentiment Chatbot", layout="centered")
st.title("Sentiment-Aware Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("You: ", "")

if st.button("Send") and user_input.strip():
    st.session_state.messages.append(("You", user_input))
    response = chatbot.get_response(user_input)
    st.session_state.messages.append(("Bot", response))

# Display chat
for sender, msg in st.session_state.messages:
    if sender == "You":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**Bot:** {msg}")
