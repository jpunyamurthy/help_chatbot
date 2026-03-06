import streamlit as st
import ollama

st.set_page_config(page_title="Chat bot")
st.title("Ollama Chatbot")
st.write("Ask a question and see the LLM's answer below.")

# simple conversation memory stored in the Streamlit session
if "messages" not in st.session_state:
    st.session_state.messages = []

user_message = st.text_input("You:", key="user_input")

if st.button("Send") and user_message:
    # add user message to history
    st.session_state.messages.append({"role": "user", "content": user_message})

    # call the local Ollama model (change the model name if needed, e.g. 'llama3:8b')
    response = ollama.chat(
        model="phi3",
        messages=st.session_state.messages,
    )

    bot_reply = response["message"]["content"]

    # add assistant reply to history
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

# display the conversation
for msg in st.session_state.messages:
    speaker = "You" if msg["role"] == "user" else "Bot"
    st.markdown(f"**{speaker}:** {msg['content']}")