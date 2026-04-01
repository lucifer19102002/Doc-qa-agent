import streamlit as st
import PyPDF2
from agent.memory import save_doc
from agent.qa_agent import answer_question

st.set_page_config(page_title="Document Q&A Agent")

st.title("📄 Document FAQ Agent")

# Upload file
uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()

    save_doc(text)
    st.success("Document uploaded and processed!")

# Ask question
question = st.text_input("Ask a question from document")

if st.button("Get Answer"):
    if question:
        with st.spinner("Thinking..."):
            answer = answer_question(question)

        st.subheader("💡 Answer")
        st.write(answer)
    else:
        st.warning("Enter a question")