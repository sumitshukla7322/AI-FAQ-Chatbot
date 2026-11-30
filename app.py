import streamlit as st

from chatbot import get_response

st.set_page_config(
    page_title="AI FAQ Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI FAQ Chatbot")

st.write("Ask questions related to Artificial Intelligence.")

question = st.text_input("Enter your question")

if st.button("Ask"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        answer = get_response(question)

        st.success(answer)