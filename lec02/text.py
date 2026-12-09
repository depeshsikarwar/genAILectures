from pypdf import PdfReader
from PIL import Image
reader = PdfReader("/Users/depeshsikarwar/Desktop/GenAI/lec02/Sample pdf/hello.pdf")
print(len(reader.pages))
for page in reader.pages:
    text=page.extract_text()
    print(text)