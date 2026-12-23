import streamlit as st
from fastembed import TextEmbedding
from core import read_chunks, embed, top_chunks, answer

st.title("Ask your PDF")
model = st.cache_resource(TextEmbedding)()
file = st.file_uploader("Upload a PDF with selectable text", type="pdf")

if file:
    if st.session_state.get("file_id") != file.file_id:
        chunks = read_chunks(file)
        if not chunks:
            st.error("No text found. This looks like a scanned PDF. Try another file.")
            st.stop()
        st.session_state.update(file_id=file.file_id, chunks=chunks,
                                vectors=embed(model, [c["text"] for c in chunks]))
    question = st.text_input("Your question")
    if question:
        passages = top_chunks(model, st.session_state.chunks, st.session_state.vectors, question)
        try:
            st.write(answer(question, passages))
        except Exception as error:
            st.error(f"Could not get an answer. Check your API key and internet. Details: {error}")
        with st.expander("Passages used"):
            for p in passages:
                st.write(f"Page {p['page']}: {p['text']}")
