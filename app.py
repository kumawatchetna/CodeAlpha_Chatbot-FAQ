import streamlit as st
from chatbot import FAQChatbot

st.set_page_config(
    page_title="CodeAlpha FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

@st.cache_resource
def load_chatbot():
    return FAQChatbot()

bot = load_chatbot()

st.title("🤖 CodeAlpha FAQ Chatbot")
st.caption("Ask questions about the CodeAlpha AI internship and its project instructions.")

with st.sidebar:
    st.header("About")
    st.write("This chatbot uses NLTK preprocessing, TF-IDF, and cosine similarity to find the closest FAQ.")
    st.write("Try asking about tasks, certificates, GitHub submission, or contact details.")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! 👋 I'm the CodeAlpha FAQ assistant. What would you like to know?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type your question here...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    answer, score = bot.get_answer(prompt)
    response = answer
    if score > 0:
        response += f"\\n\\n*FAQ match confidence (similarity): {score:.0%}*"

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.markdown(response)

with st.expander("View available FAQ questions"):
    for item in bot.faqs:
        st.markdown(f"**Q: {item['question']}**")
        st.write(item["answer"])
