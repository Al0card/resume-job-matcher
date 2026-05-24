from PyPDF2 import PdfReader
from pathlib import Path
from docx import Document



def extract_text(file_path):
    full_text = ""
    if file_path.exists():
        suffix = file_path.suffix
        if suffix == ".pdf":
                reader = PdfReader(file_path)
                for page in reader.pages:
                    full_text += page.extract_text() + "\n"
        elif suffix == ".docx":
                doc = Document(file_path)
                for para in doc.paragraphs:
                    full_text += para.text + "\n"
        else:
            raise ValueError("File should be either PDF or DOCX")
    else:
        raise ValueError(f"Path does not exist: {file_path}")
    return full_text




def main():
    file_path = Path("data/DATA_AI.pdf")
    print(extract_text((file_path)))

if __name__ == "__main__":
    main()
