from pypdf import PdfReader
from PIL import Image
import pytesseract
from pathlib import Path
path=Path("/Users/depeshsikarwar/Desktop/GenAI/lec02/Sample pdf/scanned.pdf")
output_folder=Path("output/images")
output_folder.mkdir(parents=True,exist_ok=True)
reader=PdfReader(path)
print(f"Number of pages in the PDF:{len(reader.pages)}")
print(f"Extracting images from {path} and saving to {output_folder}")
