"""Streamlit client for the Enterprise HR AI Assistant."""

import os

import requests
import streamlit as st


API_URL = os.getenv("HR_API_URL", "http://127.0.0.1:8000")
REQUEST_TIMEOUT_SECONDS = 60
SUGGESTIONS = {
    ":material/event_available: Leave entitlement": "How many annual leave days do employees receive?",
    ":material/home_work: Remote work": "What is the work-from-home policy?",
    ":material/flight: Business travel": "What are the requirements for business travel?",
}

st.set_page_config(
    page_title="HR knowledge assistant",
    page_icon=":material/support_agent:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.session_state.setdefault("messages", [])
st.session_state.setdefault("upload_notice", None)


@st.cache_data(ttl=15, show_spinner=False)
def fetch_documents():
    """Return source documents and API availability without blocking the interface."""
    try:
        response = requests.get(f"{API_URL}/documents", timeout=5)
        response.raise_for_status()
        return response.json().get("documents", []), None
    except requests.RequestException as exc:
        return [], str(exc)


def api_error(response):
    """Format an API error without assuming its response is JSON."""
    try:
        return response.json().get("detail", "The request could not be completed.")
    except ValueError:
        return "The request could not be completed."


def clear_conversation():
    st.session_state.messages = []


documents, connection_error = fetch_documents()

with st.sidebar:
    st.title("HR knowledge")
    st.caption("A private assistant for your company policy documents.")

    if connection_error:
        st.warning(
            "The knowledge service is unavailable. Start the API to chat or upload.",
            icon=":material/cloud_off:",
        )
    else:
        st.badge("Knowledge base connected", icon=":material/check_circle:", color="green")

    st.subheader("Knowledge base")
    st.metric(
        "Indexed documents",
        len(documents),
        help="PDF policy documents currently available to the assistant.",
        icon=":material/folder_open:",
        border=True,
    )
    with st.expander("View source documents", icon=":material/description:"):
        if documents:
            for filename in documents:
                st.caption(f":material/description: {filename}")
        else:
            st.caption("No policy documents are indexed yet.")

    st.subheader("Add a policy document")
    uploaded_file = st.file_uploader(
        "Choose a PDF to index",
        type=["pdf"],
        key="policy_upload",
        help="Files up to 20 MB are indexed immediately and become available to chat.",
    )
    if uploaded_file and st.button(
        "Upload and index",
        icon=":material/upload_file:",
        type="primary",
        width="stretch",
    ):
        try:
            with st.status("Indexing document…", expanded=True) as status:
                response = requests.post(
                    f"{API_URL}/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf",
                        )
                    },
                    timeout=REQUEST_TIMEOUT_SECONDS,
                )
                if response.ok:
                    result = response.json()
                    status.update("Document ready", state="complete", expanded=False)
                    st.session_state.upload_notice = (
                        "success",
                        f"{result['filename']} is ready to use ({result['chunks_indexed']} sections indexed).",
                    )
                    fetch_documents.clear()
                    st.rerun()

                status.update("Could not index document", state="error")
                st.session_state.upload_notice = ("error", api_error(response))
        except requests.RequestException as exc:
            st.session_state.upload_notice = ("error", f"Could not reach the backend: {exc}")

    if notice := st.session_state.upload_notice:
        getattr(st, notice[0])(notice[1], icon=":material/check_circle:" if notice[0] == "success" else ":material/error:")
        st.session_state.upload_notice = None

    st.space("small")
    st.button(
        "Clear conversation",
        icon=":material/delete_sweep:",
        on_click=clear_conversation,
        width="stretch",
        disabled=not st.session_state.messages,
    )
    st.caption("Answers are grounded only in documents shown above.")


with st.container(border=True):
    st.markdown(":blue-badge[Enterprise HR]")
    st.title("Policy answers, with sources.")
    st.write(
        "Ask about leave, benefits, attendance, travel, or any policy in your HR knowledge base. "
        "Every answer shows the documents used."
    )

summary_left, summary_right = st.columns(2)
summary_left.metric(
    "Available policies",
    len(documents),
    icon=":material/library_books:",
    border=True,
)
summary_right.metric(
    "Conversation messages",
    len(st.session_state.messages),
    icon=":material/forum:",
    border=True,
)

if not st.session_state.messages:
    with st.container(border=True):
        st.subheader("Start with a common question")
        st.caption("Choose a prompt below or write your own in the message box.")
        selection = st.pills(
            "Suggested questions",
            list(SUGGESTIONS),
            label_visibility="collapsed",
            key="suggested_question",
        )
        prompt = SUGGESTIONS.get(selection) if selection else None
else:
    prompt = None

for message in st.session_state.messages:
    avatar = ":material/support_agent:" if message["role"] == "assistant" else ":material/person:"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])
        if sources := message.get("sources"):
            st.caption(":material/source: Sources: " + " · ".join(sources))

chat_prompt = st.chat_input(
    "Ask a question about your HR policies",
    submit_mode="disable",
)
prompt = chat_prompt or prompt

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar=":material/person:"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar=":material/support_agent:"):
        with st.spinner("Searching the HR knowledge base…"):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"question": prompt},
                    timeout=REQUEST_TIMEOUT_SECONDS,
                )
                if response.ok:
                    result = response.json()
                    answer = result["answer"]
                    sources = result.get("sources", [])
                    st.markdown(answer)
                    if sources:
                        st.caption(":material/source: Sources: " + " · ".join(sources))
                else:
                    answer = api_error(response)
                    sources = []
                    st.error(answer, icon=":material/error:")
            except requests.RequestException:
                answer = "I couldn’t reach the HR knowledge service. Please try again shortly."
                sources = []
                st.error(answer, icon=":material/cloud_off:")

    st.session_state.messages.append(
        {"role": "assistant", "content": answer, "sources": sources}
    )
