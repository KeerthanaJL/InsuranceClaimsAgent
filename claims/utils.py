import pdfplumber
import os


def read_document(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".txt":

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

    elif extension == ".pdf":

        text = ""

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:
                text += page.extract_text() + "\n"

    else:
        text = "Unsupported File"

    return text