import streamlit as st

st.title("🤖 My Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("How can I help you...")
if prompt:
   prompt = prompt.lower()

   if "hi" in prompt:
      st.write("hello")
   elif "how are you" in prompt:
      st.write("i am fine. thank you what about you?")
   elif "not fine" in prompt:
      st.write("you seem upset. what's wrong?")
   elif "fine" in prompt:
      st.write("i wish you always stay happy")
   elif "name" in prompt:
      st.write("my name is chatbot")
   elif "bye" in prompt:
      st.write("it was nice to talk to you. I wish we meet again. Bye!")
   else:
      st.write("sorry i am not trained for that. You can ask a different question")