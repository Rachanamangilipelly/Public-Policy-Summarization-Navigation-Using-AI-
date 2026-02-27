import streamlit as st
import ollama
import pandas as pd

from ocr.ocr_engine import extract_text
from nlp.keyword_extractor import extract_keywords
from nlp.policy_analyzer import analyze_policy
from utils.pdf_export import export_pdf
from tables.table_extractor import extract_tables_from_pdf

POPPLER_PATH = r"C:\Users\Rachana\Downloads\Release-24.02.0-0\poppler-24.02.0\Library\bin"

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="Rachana's ChatGPT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Rachana's ChatGPT")
st.caption("Public Policy & AI Document Analyzer")

# ================== SESSION STATE ==================
if "chats" not in st.session_state:
    st.session_state.chats = []

if "active_chat" not in st.session_state:
    st.session_state.active_chat = -1


def ensure_chat_exists():
    if st.session_state.active_chat == -1:
        st.session_state.chats.append({
            "title": f"Chat {len(st.session_state.chats) + 1}",
            "messages": []
        })
        st.session_state.active_chat = len(st.session_state.chats) - 1


# ================== SIDEBAR ==================
with st.sidebar:
    st.header("💬 Chat History")

    if st.button("➕ New Chat"):
        st.session_state.chats.append({
            "title": f"Chat {len(st.session_state.chats) + 1}",
            "messages": []
        })
        st.session_state.active_chat = len(st.session_state.chats) - 1
        st.rerun()

    st.write("---")

    for i, chat in enumerate(st.session_state.chats):
        if st.button(chat["title"], key=f"chat_{i}"):
            st.session_state.active_chat = i
            st.rerun()


# ================== CHAT DISPLAY ==================
if st.session_state.active_chat != -1:
    for msg in st.session_state.chats[st.session_state.active_chat]["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
else:
    st.info("👈 Click 'New Chat' to start")


# ================== CONTROLS ==================
upload_category = st.selectbox(
    "Select Upload Category",
    ["Policies Only", "All Documents (PDF / Image / DOCX / Excel / CSV)"]
)

processing_mode = st.selectbox(
    "Select Processing Mode",
    ["Policy Analysis", "Document Summarization"]
)

allowed_types = (
    ["pdf"] if upload_category == "Policies Only"
    else ["pdf", "png", "jpg", "jpeg", "docx", "xlsx", "csv"]
)

uploaded = st.file_uploader(
    "Upload Document",
    type=allowed_types,
    label_visibility="collapsed"
)

# ================== CHAT INPUT ==================
prompt = st.chat_input("Ask anything or upload a document 👇")


def ask_llm(text):
    try:
        response = ollama.chat(
            model="gemma:2b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert Public Policy Analyst and AI Assistant. "
                        "Answer clearly, accurately, and simply."
                    )
                },
                {"role": "user", "content": text}
            ],
            options={"temperature": 0.2}
        )
        return response["message"]["content"]
    except Exception as e:
        return f"❌ Ollama Error: {e}"


# ================== GENERAL CHAT ==================
if prompt:
    ensure_chat_exists()

    st.session_state.chats[st.session_state.active_chat]["messages"].append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... 🤖"):
            reply = ask_llm(prompt)
            st.markdown(reply)

    st.session_state.chats[st.session_state.active_chat]["messages"].append({
        "role": "assistant",
        "content": reply
    })


# ================== DOCUMENT PROCESSING ==================
if uploaded:
    file_ext = uploaded.name.split(".")[-1].lower()

    with st.chat_message("assistant"):
        with st.spinner("Processing document... 📄"):

            ensure_chat_exists()

            # -------- EXCEL / CSV --------
            if file_ext in ["xlsx", "csv"]:
                if file_ext == "csv":
                    df = pd.read_csv(uploaded)
                else:
                    df = pd.read_excel(uploaded)

                st.markdown("### 📊 Uploaded Table Data")
                st.dataframe(df)

                summary = ask_llm(
                    f"""
                    This is structured tabular data.
                    Columns: {list(df.columns)}
                    Sample rows:
                    {df.head(10).to_string()}
                    Explain what this data represents and key insights.
                    """
                )

                response = f"""
### 📄 Document Type
Structured Data (Excel / CSV)

### 🧾 Summary
{summary}
"""

                st.markdown(response)

                st.session_state.chats[st.session_state.active_chat]["messages"].append({
                    "role": "assistant",
                    "content": response
                })

                st.stop()

            # -------- PDF / IMAGE / DOCX --------
            extracted = extract_text(uploaded, POPPLER_PATH)

            if not extracted:
                st.error("❌ No readable text found.")
            else:
                st.markdown("### 📜 Extracted Text")
                st.text_area("", extracted, height=200)

                if upload_category == "Policies Only" and processing_mode == "Policy Analysis":
                    analysis = analyze_policy(extracted)
                    keywords = extract_keywords(extracted)

                    response = f"""
### 📄 Document Type
{analysis['Document Type']}

### 🎯 Purpose / Objective
{analysis['Purpose / Objective']}

### 🔑 Key Points
- {"\n- ".join(analysis['Key Points'])}

### 📅 Important Dates / Numbers
{analysis['Important Dates / Numbers']}

### 👥 Stakeholders Affected
{analysis['Stakeholders Affected']}

### 🧾 Summary
{analysis['Summary']}

### 🗂️ Keywords
{', '.join(keywords)}
"""
                    export_pdf(analysis["Summary"])

                else:
                    summary = ask_llm(f"Summarize this document:\n\n{extracted}")
                    keywords = extract_keywords(extracted)

                    response = f"""
### 📄 Document Type
General Document

### 🧾 Summary
{summary}

### 🗂️ Keywords
{', '.join(keywords)}
"""

                st.markdown(response)

                st.session_state.chats[st.session_state.active_chat]["messages"].append({
                    "role": "assistant",
                    "content": response
                })

                # -------- TABLE EXTRACTION FROM PDF --------
                if uploaded.name.lower().endswith(".pdf"):
                    st.markdown("## 🧾 Detected Tables")
                    tables = extract_tables_from_pdf(uploaded)

                    if not tables:
                        st.info("No tables detected.")
                    else:
                        for i, table in enumerate(tables):
                            st.markdown(f"### Table {i+1}")
                            st.dataframe(table)
