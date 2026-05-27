import streamlit as st
from PyPDF2 import PdfReader

# -----------------------------------
# Title
# -----------------------------------

st.title("RAG Based Question Paper Analyzer")

st.write("Upload previous question papers PDF files")

# -----------------------------------
# Upload PDF Files
# -----------------------------------

uploaded_files = st.file_uploader(
    "Upload Previous Question Papers",
    type=["pdf"],
    accept_multiple_files=True
)

# -----------------------------------
# Process PDFs
# -----------------------------------

if uploaded_files:

    st.success("PDF files uploaded successfully!")

    all_text = ""

    # Read all uploaded PDFs
    for file in uploaded_files:

        pdf = PdfReader(file)

        # Read each page
        for page in pdf.pages:

            text = page.extract_text()

            # Add text if available
            if text:
                all_text += text + " "

    # -----------------------------------
    # Show Extracted Text
    # -----------------------------------

    st.subheader("Extracted Text")

    st.write(all_text[:3000])

    # -----------------------------------
    # Split Questions
    # -----------------------------------

    questions = all_text.split("?")

    # -----------------------------------
    # Count Repeated Questions
    # -----------------------------------

    question_count = {}

    for q in questions:

        q = q.strip()

        # Ignore very small text
        if len(q) > 20:

            if q in question_count:

                question_count[q] += 1

            else:

                question_count[q] = 1

    # -----------------------------------
    # Show Repeated Questions
    # -----------------------------------

    st.subheader("Repeated Important Questions")

    found = False

    for q, count in question_count.items():

        if count > 1:

            found = True

            st.write("Question:")
            st.write(q + "?")

            st.write(f"Repeated {count} times")

            st.write("--------------------------------")

    # If no repeated questions
    if not found:

        st.write("No repeated questions found.")

# -----------------------------------
# No File Uploaded
# -----------------------------------

else:

    st.info("Please upload PDF question papers.")