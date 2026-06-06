from pypdf import PdfReader
def extract_text(file,filename:str):
    if filename.endswith(".txt"):
        return file.read().decode()
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text +=page.extract_text() or ""
    return text 