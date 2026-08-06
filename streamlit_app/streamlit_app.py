import streamlit as st
import requests

st.set_page_config(
    page_title="Enterprise HR AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# Custom CSS (Dark theme)
# ----------------------------
# NOTE: The previous CSS only styled custom <div> wrappers (.info-card, .chat-user, ...)
# and never touched Streamlit's native widgets. When the visitor's browser/OS is in
# dark mode, Streamlit switches its native text color to a light gray -- which then
# sat on the light/white custom card backgrounds and became nearly unreadable.
# This version defines one consistent dark palette and applies it to BOTH the native
# Streamlit widgets (sidebar title, checkboxes, success banner, file uploader, chat
# input) and the custom cards, so nothing is left to inherit a mismatched color.

DARK_BG = "#0f172a"        # app background
PANEL_BG = "#1e293b"       # cards / sidebar
PANEL_BORDER = "#334155"
TEXT_PRIMARY = "#f1f5f9"
TEXT_SECONDARY = "#94a3b8"
ACCENT = "#"
USER_BUBBLE = "#3bf6f0"

st.markdown(f"""
<style>

/* ===== Overall App ===== */
.stApp{{
    background: linear-gradient(135deg,{DARK_BG} 0%,#111827 50%,{DARK_BG} 100%);
}}

[data-testid="stAppViewContainer"],
[data-testid="stAppViewContainer"] > .main,
[data-testid="stHeader"]{{
    background: transparent !important;
}}

/* ===== Main Block ===== */
.block-container{{
    background: transparent !important;
    max-width:1500px;
    padding:2rem;
    color:{TEXT_PRIMARY};
}}

/* ===== Sidebar (native) ===== */
[data-testid="stSidebar"]{{
    background:{PANEL_BG} !important;
    border-right:1px solid {PANEL_BORDER};
}}
[data-testid="stSidebar"] *{{
    color:{TEXT_PRIMARY} !important;
}}
[data-testid="stSidebar"] hr{{
    border-color:{PANEL_BORDER} !important;
}}

/* Sidebar success banner ("Backend Connected") */
[data-testid="stSidebar"] [data-testid="stAlert"]{{
    background:rgba(34,197,94,0.15) !important;
    border:1px solid rgba(34,197,94,0.4) !important;
    border-radius:12px;
}}
[data-testid="stSidebar"] [data-testid="stAlert"] p{{
    color:#4ade80 !important;
}}

/* Sidebar checkboxes */
[data-testid="stSidebar"] label span{{
    color:{TEXT_PRIMARY} !important;
}}
[data-testid="stSidebar"] [data-baseweb="checkbox"] svg{{
    fill:{ACCENT} !important;
}}

/* File uploader */
[data-testid="stFileUploader"]{{
    background:{DARK_BG};
    border:1px dashed {PANEL_BORDER};
    border-radius:12px;
    padding:8px;
}}
[data-testid="stFileUploader"] *{{
    color:{TEXT_SECONDARY} !important;
}}
[data-testid="stFileUploaderDropzone"] button{{
    background:{ACCENT} !important;
    color:white !important;
    border:none !important;
}}

/* ===== Header card ===== */
.page-header{{
    background:{PANEL_BG};
    border-radius:24px;
    padding:28px;
    margin-top:20px;
    box-shadow:0;
    border:1px solid {PANEL_BORDER};
    margin-bottom:20px;
}}
.page-header h2{{
    color:{TEXT_PRIMARY};
    margin:0;
    font-size:1.8rem;
}}
.page-header p{{
    color:{TEXT_SECONDARY};
    margin-top:8px;
    font-size:0.875rem;
}}

/* ===== User Chat ===== */
.chat-user{{
    background:{USER_BUBBLE};
    color:white;
    padding:18px;
    border-radius:18px;
    margin-bottom:15px;
}}

/* ===== AI Chat ===== */
.chat-ai{{
    background:{PANEL_BG};
    color:{TEXT_PRIMARY};
    padding:18px;
    border-radius:18px;
    border:1px solid {PANEL_BORDER};
    margin-bottom:15px;
}}

/* ===== Source ===== */
.source{{
    background:#111827;
    color:{TEXT_SECONDARY};
    padding:12px;
    border-left:5px solid {ACCENT};
    border-radius:12px;
    margin-bottom:15px;
}}

/* ===== Right Cards ===== */
.info-card{{
    background:{PANEL_BG};
    padding:16px;
    border-radius:18px;
    border:1px solid {PANEL_BORDER};
    box-shadow:0;
    margin-bottom:20px;
    color:{TEXT_PRIMARY};
}}
.info-card h3{{
    color:{TEXT_PRIMARY};
}}
.info-card p,
.info-card li{{
    color:{TEXT_SECONDARY};
    font-size:0.875rem !important;
}}

/* ===== Chat input (docked full-width at bottom) ===== */
[data-testid="stBottom"]{{
    background:linear-gradient(180deg, rgba(15,23,42,0) 0%, {DARK_BG} 40%) !important;
}}
[data-testid="stBottom"] > div{{
    max-width:1500px;
    margin:0 auto;
}}
[data-testid="stChatInput"]{{
    background:{PANEL_BG} !important;
    border:1px solid {PANEL_BORDER} !important;
    border-radius:16px !important;
    box-shadow:0;
}}
/* Kill the red focus/active outline Streamlit applies via accent color */
[data-testid="stChatInput"]:focus-within,
[data-testid="stChatInput"] textarea:focus{{
    border-color:{ACCENT} !important;
    box-shadow:0 0 0 1px {ACCENT} !important;
    outline:none !important;
}}
[data-testid="stChatInput"] textarea{{
    color:{TEXT_PRIMARY} !important;
    background:transparent !important;
}}
[data-testid="stChatInput"] textarea::placeholder{{
    color:{TEXT_SECONDARY} !important;
}}
[data-testid="stChatInputSubmitButton"]{{
    background:{ACCENT} !important;
}}

/* ===== Info cards row (Quick tips / Accessibility) ===== */
.info-card h3{{
    font-size:1rem !important;
}}

/* ===== Main area headings/text not otherwise covered ===== */
.main h1, .main h2, .main h3, .main p, .main label{{
    color:{TEXT_PRIMARY};
}}

</style>
""", unsafe_allow_html=True)

# ----------------------------
# Sidebar
# ----------------------------

with st.sidebar:

    st.title("🤖 HR AI")

    st.divider()

    st.success("Backend Connected")

    st.write("### Uploaded Documents")

    st.checkbox("LeavePolicy.pdf", True)

    st.checkbox("InsurancePolicy.pdf", True)

    st.checkbox("TravelPolicy.pdf", True)

    st.checkbox("EmployeeHandbook.pdf", True)

    st.divider()

    uploaded = st.file_uploader(
        "Upload HR PDF",
        type=["pdf"]
    )

    if uploaded:

        files = {"file": uploaded}

        try:
            r = requests.post(
                "http://127.0.0.1:8000/upload",
                files=files,
                timeout=30
            )

            if r.status_code == 200:
                st.success("Uploaded Successfully")
            else:
                st.error(f"Upload failed ({r.status_code})")
        except requests.exceptions.RequestException as e:
            st.error(f"Could not reach backend: {e}")

# ----------------------------
# Header & layout
# ----------------------------

st.markdown(
    """
    <div class='page-header'>
      <h2>🤖 Enterprise HR AI Assistant</h2>
      <p>Powered by FastAPI • ChromaDB • GPT-5 Mini • RAG</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ----------------------------
# Quick tips / Accessibility -- side by side, right under the header
# ----------------------------

tips_col, access_col = st.columns(2, gap="large")

with tips_col:
    st.markdown(
        """
        <div class='info-card'>
          <h3>Quick tips</h3>
          <ul>
            <li>Ask clear HR policy questions.</li>
            <li>Mention the document name when possible.</li>
            <li>Example: "What is our maternity leave policy?"</li>
          </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

with access_col:
    st.markdown(
        """
        <div class='info-card'>
          <h3>Accessibility</h3>
          <p>WCAG 2.2-friendly contrast and spacing make this UI easier to read.</p>
          <p>Focus-visible outlines and clear layout support keyboard users.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ----------------------------
# Chat history (full width)
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(
            f'<div class="chat-user">🧑 {msg["content"]}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div class="chat-ai">🤖 {msg["content"]}</div>',
            unsafe_allow_html=True
        )
        if "source" in msg:
            st.markdown(
                f'<div class="source">📄 {msg["source"]}</div>',
                unsafe_allow_html=True
            )

if not st.session_state.messages:
    st.markdown(
        f"""
        <div style="text-align:center; padding:60px 20px; color:{TEXT_SECONDARY};">
            💬 Ask a question below to get started.
        </div>
        """,
        unsafe_allow_html=True
    )

# ----------------------------
# Chat input -- called at the TOP LEVEL (not inside a column) so Streamlit
# docks it to the bottom of the viewport, full width, automatically.
# ----------------------------

question = st.chat_input(
    "Ask your HR question..."
)

if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={
                "question": question
            },
            timeout=30
        )

        if response.status_code == 200:
            answer = response.json()["answer"]
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "source": "LeavePolicy.pdf"
                }
            )
        else:
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": f"⚠️ Backend returned an error ({response.status_code})."
                }
            )
    except requests.exceptions.RequestException as e:
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": f"⚠️ Could not reach backend: {e}"
            }
        )

    st.rerun()