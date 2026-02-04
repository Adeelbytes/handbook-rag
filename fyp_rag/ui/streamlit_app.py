import streamlit as st
from fyp_rag.prompt import qa

st.set_page_config(page_title="FYP Handbook RAG", layout="centered")
st.title("FYP Handbook Assistant")

question = st.text_input("Ask something about the handbook:")
if st.button("Ask"):
    with st.spinner("Retrieving..."):
        answer, src = qa(question)
    st.markdown(answer)
    if src:
        with st.expander("Sources (page refs)"):
            for page, txt in src:
                st.markdown(f"*p. {page}* — {txt[:200]}...")