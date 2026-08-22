"""Streamlit client for the Enterprise HR AI Assistant."""

import os
from html import escape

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
    page_title="PeopleOps — HR knowledge assistant",
    page_icon=":material/support_agent:",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_product_styles(light_mode: bool):
    """Apply the selected appearance without changing Streamlit behavior."""
    palette = (
        """
        :root {
          --poise-cyan: #0f9f9a;
          --poise-violet: #6d5ce8;
          --poise-muted: #52627c;
          --poise-line: rgba(71, 85, 105, 0.18);
          --poise-page: #f5f7fb;
          --poise-sidebar: rgba(255, 255, 255, 0.96);
          --poise-surface: rgba(255, 255, 255, 0.84);
          --poise-chat: rgba(255, 255, 255, 0.96);
          --poise-text: #15213a;
          --poise-input: #ffffff;
          --poise-control: #ffffff;
          --poise-shadow: 0 12px 38px rgba(15, 23, 42, 0.1);
        }

        .stApp, [data-testid="stAppViewContainer"] { color: var(--poise-text); }
        .stApp {
          background:
            radial-gradient(850px 380px at 88% -10%, rgba(15, 159, 154, 0.12), transparent 55%),
            radial-gradient(640px 320px at 15% 0%, rgba(109, 92, 232, 0.1), transparent 58%),
            var(--poise-page);
        }
        [data-testid="stSidebar"] { background: var(--poise-sidebar); }
        [data-testid="stMetric"], [data-testid="stChatMessage"],
        [data-testid="stVerticalBlockBorderWrapper"] {
          background: var(--poise-surface) !important;
        }
        [data-testid="stChatMessage"] { background: var(--poise-chat) !important; }
        [data-testid="stTextInputRootElement"], [data-testid="stChatInput"] {
          background: var(--poise-input) !important;
        }
        [data-testid="stTextInputRootElement"] input, [data-testid="stChatInput"] textarea,
        [data-testid="stSidebar"] { color: var(--poise-text); }
        """
        if light_mode
        else """
        :root {
          --poise-cyan: #55e6df;
          --poise-violet: #8d7cff;
          --poise-muted: #9eacc4;
          --poise-line: rgba(148, 163, 184, 0.18);
          --poise-page: #0b1020;
          --poise-sidebar: rgba(9, 14, 28, 0.96);
          --poise-surface: rgba(20, 30, 53, 0.72);
          --poise-chat: rgba(15, 23, 42, 0.68);
          --poise-text: #e5e7eb;
          --poise-input: #101827;
          --poise-control: #0b1020;
          --poise-shadow: 0 12px 38px rgba(0, 0, 0, 0.28);
        }

        .stApp, [data-testid="stAppViewContainer"] { color: var(--poise-text); }
        .stApp {
          background:
            radial-gradient(850px 380px at 88% -10%, rgba(85, 230, 223, 0.12), transparent 55%),
            radial-gradient(640px 320px at 15% 0%, rgba(141, 124, 255, 0.12), transparent 58%),
            var(--poise-page);
        }
          [data-testid="stSidebar"] { background: var(--poise-sidebar); }
        """
    )
    st.markdown(
        "<style>" + palette + """
          [data-testid="stAppViewContainer"] > .main {
            padding-top: 2.25rem;
          }

          .block-container {
            max-width: 1060px;
            padding-bottom: 7rem;
          }

          [data-testid="stSidebar"] {
            border-right: 1px solid var(--poise-line);
          }

          [data-testid="stHeader"],
          [data-testid="stToolbar"],
          [data-testid="stBottom"] {
            background: var(--poise-control) !important;
          }

          [data-testid="stBottom"] > div {
            background: var(--poise-control) !important;
            border-top: 1px solid var(--poise-line);
          }

          [data-testid="stChatInput"],
          [data-testid="stChatInput"] > div,
          [data-testid="stChatInput"] textarea,
          [data-testid="stTextInputRootElement"],
          [data-testid="stTextInputRootElement"] input,
          [data-testid="stFileUploaderDropzone"] {
            background: var(--poise-input) !important;
            color: var(--poise-text) !important;
          }

          [data-testid="stChatInput"] textarea::placeholder,
          [data-testid="stTextInputRootElement"] input::placeholder {
            color: var(--poise-muted) !important;
            opacity: 1;
          }

          .stApp [data-testid="stMarkdownContainer"],
          .stApp [data-testid="stMarkdownContainer"] p,
          .stApp [data-testid="stMarkdownContainer"] li,
          .stApp [data-testid="stMetricValue"],
          .stApp label,
          [data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
          [data-testid="stSidebar"] label {
            color: var(--poise-text);
          }

          [data-testid="stSidebar"] .block-container {
            padding-top: 1.35rem;
          }

          h1, h2, h3 {
            letter-spacing: -0.03em;
          }

          h1 {
            font-size: clamp(2rem, 4vw, 3rem) !important;
            line-height: 1.05;
          }

          [data-testid="stMetric"] {
            background: var(--poise-surface);
            border: 1px solid var(--poise-line);
            border-radius: 16px;
            padding: 0.8rem 0.95rem;
          }

          [data-testid="stMetricLabel"] {
            color: var(--poise-muted);
          }

          [data-testid="stChatMessage"] {
            border: 1px solid var(--poise-line);
            border-radius: 16px;
            padding: 0.8rem 0.95rem;
            margin-bottom: 0.75rem;
            background: var(--poise-chat);
          }

          [data-testid="stChatMessage"][data-testid*="user"] {
            background: rgba(85, 230, 223, 0.08);
          }

          [data-testid="stChatInput"] {
            background: var(--poise-input);
            border-radius: 16px;
            border: 1px solid rgba(85, 230, 223, 0.38);
            box-shadow: var(--poise-shadow);
          }

          .hr-kicker {
            color: var(--poise-cyan);
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
          }

          .hr-hero-copy {
            color: var(--poise-muted);
            font-size: 1.04rem;
            max-width: 42rem;
            line-height: 1.6;
          }

          .hr-brand {
            display: flex;
            align-items: center;
            gap: 0.7rem;
            margin-bottom: 0.35rem;
          }

          .hr-brand-mark {
            display: grid;
            place-items: center;
            width: 2.25rem;
            height: 2.25rem;
            border-radius: 10px;
            color: #09111e;
            font-weight: 800;
            background: linear-gradient(135deg, var(--poise-cyan), var(--poise-violet));
          }

          .hr-brand-title {
            font-size: 1.15rem;
            font-weight: 750;
            letter-spacing: -0.03em;
          }

          .hr-source-list {
            display: grid;
            gap: 0.35rem;
            margin-top: 0.25rem;
          }

          .hr-source-item {
            overflow: hidden;
            color: var(--poise-muted);
            font-size: 0.83rem;
            text-overflow: ellipsis;
            white-space: nowrap;
          }

          @media (max-width: 640px) {
            [data-testid="stAppViewContainer"] > .main { padding-top: 1rem; }
            .block-container { padding-left: 1rem; padding-right: 1rem; }
            h1 { font-size: 2rem !important; }
          }
        </style>
        """,
        unsafe_allow_html=True,
    )

st.session_state.setdefault("messages", [])
st.session_state.setdefault("upload_notice", None)
st.session_state.setdefault("light_mode", False)
with st.sidebar:
    light_mode = st.toggle(
        "Light appearance",
        key="light_mode",
        help="Use the brighter workspace palette.",
    )
apply_product_styles(light_mode)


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
    st.markdown(
        """
        <div class="hr-brand">
          <span class="hr-brand-mark">P</span>
          <span class="hr-brand-title">PeopleOps AI</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption("A private workspace for trusted policy answers.")

    if connection_error:
        st.warning(
            "The knowledge service is unavailable. Start the API to chat or upload.",
            icon=":material/cloud_off:",
        )
    else:
        st.badge("Knowledge base connected", icon=":material/check_circle:", color="green")

    st.divider()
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
            source_items = "".join(
                f'<div class="hr-source-item">• {escape(filename)}</div>'
                for filename in documents
            )
            st.markdown(
                f'<div class="hr-source-list">{source_items}</div>',
                unsafe_allow_html=True,
            )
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
    st.markdown('<div class="hr-kicker">Enterprise HR knowledge base</div>', unsafe_allow_html=True)
    st.title("Get a clear policy answer, fast.")
    st.markdown(
        '<p class="hr-hero-copy">Ask about leave, benefits, attendance, travel, or remote work. '
        'Every response is grounded in your indexed company documents and includes its sources.</p>',
        unsafe_allow_html=True,
    )

summary_left, summary_middle, summary_right = st.columns(3)
summary_left.metric(
    "Available policies",
    len(documents),
    icon=":material/library_books:",
    border=True,
)
summary_middle.metric(
    "Conversation messages",
    len(st.session_state.messages),
    icon=":material/forum:",
    border=True,
)
summary_right.metric(
    "Answer mode",
    "Grounded",
    icon=":material/verified_user:",
    border=True,
)

if not st.session_state.messages:
    with st.container(border=True):
        st.markdown("#### What would you like to know?")
        st.caption("Choose a common question or write your own below.")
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
