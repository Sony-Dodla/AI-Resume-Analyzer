from pdfminer.high_level import extract_text

def extract_resume_text(uploaded_file):
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    text = extract_text("temp_resume.pdf")
    return text