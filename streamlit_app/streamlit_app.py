"""Streamlit client for the Enterprise HR AI Assistant."""

import os

import requests
import streamlit as st


API_URL = os.getenv("HR_API_URL", "http://127.0.0.1:8000")
REQUEST_TIMEOUT_SECONDS = 60
SUGGESTIONS = {
    "Leave entitlement": "How many annual leave days do employees receive?",
    "Remote work": "What is the work-from-home policy?",
    "Travel approval": "What are the requirements for business travel?",
}

st.set_page_config(
    page_title="HR knowledge assistant",
    page_icon=":material/support_agent:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.session_state.setdefault("messages", [])
st.session_state.setdefault("upload_notice", None)


@st.cache_data(ttl=15)
def fetch_documents():
    """Return the currently indexed source documents, if the API is available."""
    try:
        response = requests.get(f"{API_URL}/documents", timeout=5)
        response.raise_for_status()
        return response.json().get("documents", []), None
    except requests.RequestException as exc:
        return [], str(exc)


def clear_chat():
    st.session_state.messages = []


with st.sidebar:
    st.title("HR knowledge")
    st.caption("Ask questions grounded in your company policy documents.")

    documents, connection_error = fetch_documents()
    if connection_error:
        st.warning("The API is unavailable. Start the FastAPI backend to chat or upload.", icon=":material/cloud_off:")
    else:
        st.badge("Knowledge base connected", icon=":material/check_circle:", color="green")

    st.subheader("Source documents")
    if documents:
        for filename in documents:
            st.caption(f":material/description: {filename}")
    else:
        st.caption("No indexed documents found yet.")

    st.subheader("Add a policy document")
    uploaded_file = st.file_uploader(
        "Upload a PDF to the knowledge base",
        type=["pdf"],
        key="policy_upload",
    )
    if uploaded_file and st.button("Upload and index", icon=":material/upload_file:", type="primary", width="stretch"):
        try:
            with st.status("Indexing PDF…", expanded=True) as status:
                response = requests.post(
                    f"{API_URL}/upload",
                    files={"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")},
                    timeout=REQUEST_TIMEOUT_SECONDS,
                )
                if response.ok:
                    result = response.json()
                    status.update(label="Document ready", state="complete", expanded=False)
                    st.session_state.upload_notice = (
                        "success",
                        f"Indexed {result['filename']} ({result['chunks_indexed']} sections).",
                    )
                    fetch_documents.clear()
                    st.rerun()
                detail = response.json().get("detail", "Upload failed.")
                status.update(label="Could not index document", state="error")
                st.session_state.upload_notice = ("error", detail)
        except requests.RequestException as exc:
            st.session_state.upload_notice = ("error", f"Could not reach the backend: {exc}")

    notice = st.session_state.upload_notice
    if notice:
        getattr(st, notice[0])(notice[1])
        st.session_state.upload_notice = None

    st.button("Clear conversation", icon=":material/delete_sweep:", on_click=clear_chat, width="stretch")


st.title("How can I help with HR today?")
st.caption("Answers are generated only from the policies currently indexed in the knowledge base.")

if not st.session_state.messages:
    with st.container(border=True):
        st.subheader("Start with a policy question")
        st.write("Try one of these common questions, or write your own below.")
        selection = st.pills(
            "Suggested questions",
            list(SUGGESTIONS),
            label_visibility="collapsed",
            key="suggested_question",
        )
        if selection:
            prompt = SUGGESTIONS[selection]
        else:
            prompt = None
else:
    prompt = None

for message in st.session_state.messages:
    avatar = ":material/support_agent:" if message["role"] == "assistant" else None
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if sources := message.get("sources"):
            st.caption(":material/source: Sources: " + ", ".join(sources))

chat_prompt = st.chat_input("Ask about leave, benefits, travel, attendance, or another policy", submit_mode="disable")
prompt = chat_prompt or prompt

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar=":material/support_agent:"):
        with st.spinner("Searching your HR knowledge base…"):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"question": prompt},
                    timeout=REQUEST_TIMEOUT_SECONDS,
                )
                response.raise_for_status()
                result = response.json()
                answer = result["answer"]
                sources = result.get("sources", [])
                st.markdown(answer)
                if sources:
                    st.caption(":material/source: Sources: " + ", ".join(sources))
            except requests.RequestException as exc:
                answer = "I couldn’t reach the HR backend. Please check that it is running and try again."
                sources = []
                st.error(f"{answer}\n\nTechnical detail: {exc}", icon=":material/error:")

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )
