import streamlit as st
from crew_setup import run_suggestion_agent, run_enhancement_agent, create_pdf_from_text
from PyPDF2 import PdfReader

st.set_page_config(page_title="AI Resume Enhancer", layout="wide", page_icon="📄")
st.title("📄 AI Resume Enhancer with Suggestions")

# Upload resume
uploaded_file = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])
if uploaded_file:
    reader = PdfReader(uploaded_file)
    resume_text = "".join([p.extract_text() + "\n" for p in reader.pages])
    st.session_state["resume_text"] = resume_text

# User prompt
user_prompt = st.text_area("What improvements do you want?", placeholder="e.g., more professional, highlight achievements, creative layout...")

# STEP 1: Generate suggestions
if st.button("📝 Get Suggestions"):
    if "resume_text" not in st.session_state:
        st.error("Upload a resume first")
    elif not user_prompt.strip():
        st.error("Enter instructions for suggestions")
    else:
        with st.spinner("Generating suggestions..."):
            suggestions = run_suggestion_agent(st.session_state["resume_text"], user_prompt)
            st.session_state["suggestions"] = suggestions
            st.success("✅ Suggestions generated!")

# Show suggestions
if "suggestions" in st.session_state:
    st.subheader("Suggestions for Resume Improvement")
    st.text_area("Suggestions", value=st.session_state["suggestions"], height=200)
    approved_suggestions = st.text_area("Approve/Modify Suggestions for Enhancement", value=st.session_state["suggestions"], height=150)

    # STEP 2: Generate enhanced resume
    if st.button("💻 Generate Enhanced Resume PDF"):
        with st.spinner("Enhancing resume..."):
            enhanced_text = run_enhancement_agent(st.session_state["resume_text"], approved_suggestions)
            st.session_state["enhanced_text"] = enhanced_text
            st.success("✅ Resume enhanced!")

# Show enhanced resume and download PDF
if "enhanced_text" in st.session_state:
    st.subheader("Enhanced Resume Preview")
    st.text_area("Enhanced Resume", value=st.session_state["enhanced_text"], height=400)

    pdf_buffer = create_pdf_from_text(st.session_state["enhanced_text"])
    st.download_button(
        "📥 Download Enhanced Resume PDF",
        data=pdf_buffer,
        file_name="enhanced_resume.pdf",
        mime="application/pdf"
    )

    if st.button("🔁 Regenerate"):
    # Clear the enhanced resume so user can regenerate
        if "enhanced_text" in st.session_state:
            del st.session_state["enhanced_text"]
    if "suggestions" in st.session_state:
        del st.session_state["suggestions"]
    st.success("✅ Ready to regenerate. Please click '📝 Get Suggestions' again.")

