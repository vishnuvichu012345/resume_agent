import pdfplumber,docx2txt,os

def extract_text_from_resume(file_path: str) -> str:
    if file_path.endswith('.pdf'):
        with pdfplumber.open(file_path) as pdf:
            return "\n".join(page.extract_text() or "" for page in pdf.pages) 
    elif file_path.endswith('.docx'):
        return docx2txt.process(file_path)
    else:
        return ""