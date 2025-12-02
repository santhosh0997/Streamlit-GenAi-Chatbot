from dotenv import load_dotenv
import os
import streamlit as st
from langchain_groq import ChatGroq

# load environment variables from .env file
load_dotenv()


#streamlit page setup

st.set_page_config(
    page_title = "Chatbot",
    page_icon = "🤖",
    layout = "centered",

)

st.title("🤖 Generative AI Chatbot")

# Initiate chat history

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# showing chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# llm initialization

llm = ChatGroq(
    model = "llama-3.3-70b-versatile",
    temperature = 0.0,
)
# user input
user_prompt = st.chat_input("Ask ChatBot....")

if user_prompt:
    # display user message in chat message container
    st.chat_message("user").markdown(user_prompt)

    # add user message to chat history
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    # get response from llm
    response = llm.invoke(
        input = [{"role":"system","content": "You are a helpful chat assistant. Be consise and accurate."}, *st.session_state.chat_history]
    )
    assistant_response = response.content

    # add bot response to chat history
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})
    # display the bot response

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
        






