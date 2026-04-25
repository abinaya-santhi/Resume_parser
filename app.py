import streamlit as st
from utils import extract_text_from_pdf, extract_text_from_docx
from parser import parse_resume

# Page config
st.set_page_config(page_title="AI Resume Parser", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
        color: white;
    }
    .card {
        background-color: #1c1f26;
        padding: 15px;
        border-radius: 12px;
        margin-bottom: 10px;
    }
    .title {
        font-size: 30px;
        font-weight: bold;
        color: #4CAF50;
    }
    .subtitle {
        font-size: 16px;
        color: #aaa;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">📄 AI Resume Parser</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload a resume and extract structured insights instantly</div>', unsafe_allow_html=True)

st.write("")

# Layout
col1, col2 = st.columns([1, 2])

# LEFT SIDE
with col1:
    st.subheader("📤 Upload Resume")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "docx"])

    st.write("")
    parse_btn = st.button("🚀 Parse Resume")

# RIGHT SIDE
with col2:
    st.subheader("📃 Resume Preview")

    text = ""

    if uploaded_file:
        st.success("File uploaded successfully!")

        # Extract text
        try:
            if uploaded_file.name.endswith(".pdf"):
                text = extract_text_from_pdf(uploaded_file)
            else:
                text = extract_text_from_docx(uploaded_file)

            st.text_area("Extracted Text", text, height=250)

        except Exception as e:
            st.error(f"Error reading file: {e}")

    st.write("")

    st.subheader("📊 Parsed Information")

    if parse_btn and text:
        with st.spinner("Analyzing resume with AI..."):
            try:
                result = parse_resume(text)

                colA, colB = st.columns(2)

                with colA:
                    st.markdown(f'<div class="card"><b>👤 Name:</b> {result.name}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="card"><b>📧 Email:</b> {result.email}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="card"><b>📱 Phone:</b> {result.phone}</div>', unsafe_allow_html=True)

                with colB:
                    st.markdown(f'<div class="card"><b>🛠 Skills:</b><br>{", ".join(result.skills)}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="card"><b>🎓 Education:</b><br>{", ".join(result.education)}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="card"><b>💼 Experience:</b><br>{", ".join(result.experience)}</div>', unsafe_allow_html=True)

                st.markdown(f'<div class="card"><b>🚀 Projects:</b><br>{", ".join(result.projects)}</div>', unsafe_allow_html=True)

                # Optional: Download JSON
                st.download_button(
                    "⬇ Download Parsed Data",
                    data=str(result.dict()),
                    file_name="parsed_resume.json"
                )

            except Exception as e:
                st.error(f"Error parsing resume: {e}")

    elif parse_btn and not text:
        st.warning("Please upload a valid resume first.")