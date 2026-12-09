from load import load_pdf
from embed import build_vector_store 
from split import split_txt
from retrive import ask
import time

pdf_path="/Users/depeshsikarwar/Desktop/GenAI/lec03/sample.pdf"
GOLDEN_SET = [
    (
        "What is Document Ingestion?",
        "Document Ingestion is the process of extracting information from documents for use in Generative AI pipelines.",
        "extracting information"
    ),
    (
        "Which parser libraries are used for PDF files?",
        "The parser libraries used for PDF files are pypdf and pdfplumber.",
        "pypdf / pdfplumber"
    ),
    (
        "What information should be retained in metadata when chunking multi-page PDFs for RAG?",
        "Page numbers and section headings should be retained in chunk metadata to ensure retrieved passages can be accurately cited.",
        "page numbers and section headings"
    )
]

