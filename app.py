import os

import streamlit as st

from answer import ask, unsupported_pages
from retrieval import Retriever, chunk_pages, read_pages

st.set_page_config(page_title="Study Buddy", page_icon="📚")
st.title("📚 Study Buddy")
st.caption("Ask your notes a question and see which page the answer came from.")


@st.cache_resource(show_spinner="Reading your PDF…", max_entries=5)
def load(_file, file_id: str) -> Retriever:
    return Retriever(chunk_pages(read_pages(_file)))


with st.sidebar:
    upload = st.file_uploader("Your PDF", type="pdf")
    key = st.text_input("Gemini API key", type="password") or os.getenv("GEMINI_API_KEY", "")
    st.caption("Without a key, the app still finds the matching pages.")

if not upload:
    st.info("Upload a PDF in the sidebar to start.")
    st.stop()
try:
    retriever = load(upload, upload.file_id)
except Exception as error:
    st.error(f"Could not read this PDF. {error}")
    st.stop()

question = st.chat_input("Ask something about your document")
if question:
    st.chat_message("user").write(question)
    hits = retriever.search(question)
    chunks = [chunk for chunk, _ in hits]
    with st.chat_message("assistant"):
        if not hits:
            st.write("I couldn't find that in the document.")
        elif key:
            try:
                reply = ask(key, question, chunks)
                st.write(reply)
                if wrong := unsupported_pages(reply, chunks):
                    st.warning(f"Check this answer: it cites pages that weren't used: {sorted(wrong)}")
            except Exception as error:
                st.error(f"Gemini could not answer: {error}")
        else:
            st.write("Closest matches in your document:")
        for chunk, score in hits:
            with st.expander(f"Page {chunk.page} · match {score:.2f}"):
                st.write(chunk.text)
