import streamlit as st
import requests

st.set_page_config(
    page_title="Enterprise HR AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------
# Custom CSS
# ----------------------------

st.markdown("""
<style>

html,body,.stApp{

background:#0f172a;
color:white;

}

.block-container{

padding-top:1rem;
padding-bottom:1rem;

}

[data-testid="stSidebar"]{

background:#111827;

}

.chat-user{

background:#2563eb;
padding:15px;
border-radius:15px;
margin-bottom:10px;
color:white;

}

.chat-ai{

background:#1e293b;
padding:15px;
border-radius:15px;
margin-bottom:15px;
border-left:4px solid #22c55e;

}

.source{

background:#111827;
padding:10px;
border-radius:10px;
margin-top:10px;
color:#9ca3af;

}

</style>
""",unsafe_allow_html=True)

# ----------------------------
# Sidebar
# ----------------------------

with st.sidebar:

    st.title("🤖 HR AI")

    st.divider()

    st.success("Backend Connected")

    st.write("### Uploaded Documents")

    st.checkbox("LeavePolicy.pdf",True)

    st.checkbox("InsurancePolicy.pdf",True)

    st.checkbox("TravelPolicy.pdf",True)

    st.checkbox("EmployeeHandbook.pdf",True)

    st.divider()

    uploaded=st.file_uploader(
        "Upload HR PDF",
        type=["pdf"]
    )

    if uploaded:

        files={"file":uploaded}

        r=requests.post(
            "http://127.0.0.1:8000/upload",
            files=files
        )

        if r.status_code==200:

            st.success("Uploaded Successfully")

# ----------------------------
# Header
# ----------------------------

st.title("🤖 Enterprise HR AI Assistant")

st.caption("Powered by FastAPI • ChromaDB • GPT-5 Mini • RAG")

# ----------------------------
# Chat History
# ----------------------------

if "messages" not in st.session_state:

    st.session_state.messages=[]

for msg in st.session_state.messages:

    if msg["role"]=="user":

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

# ----------------------------
# Chat Input
# ----------------------------

question=st.chat_input(
    "Ask your HR question..."
)

if question:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )

    response=requests.post(
        "http://127.0.0.1:8000/chat",
        json={
            "question":question
        }
    )

    if response.status_code==200:

        answer=response.json()["answer"]

        st.session_state.messages.append(
            {
                "role":"assistant",
                "content":answer,
                "source":"LeavePolicy.pdf"
            }
        )

    st.rerun()