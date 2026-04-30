import pdfplumber 
import os


def extract_text(file_path:str)->str:
    """Extract text from a pdf file or text"""

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"The file {file_path} does not exist.")
    

    # text file 

    if file_path.endswith('.txt'):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
        
    # pdf file
    
    if file_path.endswith('.pdf'):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text
    raise ValueError("Unsupported file format. Only .pdf and .txt are supported.")



