
import streamlit as st
from pathlib import Path

from agents.orchestrator import run_multi_agent
from rag.vector_store import create_vector_store


# Page configuration
st.set_page_config(
    page_title="Intelligent Document Assistant",
    page_icon="📚",
    layout="wide"
)

# Application title
st.title("📚 Intelligent Document Assistant")
st.caption("Multi-Agent RAG powered by Python, FAISS, LangGraph and Ollama")

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Document Management")

    uploaded_files = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process Documents", use_container_width=True):

        if uploaded_files:

            documents_path = Path("documents")
            documents_path.mkdir(exist_ok=True)

            for uploaded_file in uploaded_files:

                file_path = documents_path / uploaded_file.name

                file_path.write_bytes(uploaded_file.getvalue())

            with st.spinner("Processing documents..."):
                create_vector_store()

            st.success("Documents processed successfully!")

        else:
            st.warning("Please upload PDF documents first.")

    st.divider()

    st.subheader("Project Information")
    st.write("🔹 Local Embeddings")
    st.write("🔹 FAISS Vector Database")
    st.write("🔹 Ollama LLM")
    st.write("🔹 LangGraph Multi-Agent System")


# Display previous conversations
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("View Sources"):
                for source in message["sources"]:
                    st.write(
                        f"File: {source['source']} | "
                        f"Page: {source['page']}"
                    )


# User input
question = st.chat_input("Ask something about your documents...")

if question:

    # Display user question
    with st.chat_message("user"):
        st.markdown(question)

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # Generate answer
    with st.chat_message("assistant"):

        with st.spinner("AI agents are working..."):

            try:
                result = run_multi_agent(question)

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                with st.expander("View Sources"):
                    for source in sources:
                        st.write(
                            f"File: {source['source']} | "
                            f"Page: {source['page']}"
                        )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:

                st.error(f"Something went wrong: {error}")
