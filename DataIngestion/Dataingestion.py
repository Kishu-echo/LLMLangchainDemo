from langchain_community.document_loaders import TextLoader

## Text Loader
##print('Text Loader ......')
textLoader = TextLoader('speech.txt')
txtDocs=textLoader.load()
#print(txtDocs)

## Pdf Loader
print('PyPdf Loader ................................')
from langchain_community.document_loaders import PyPDFLoader, PyMuPDFLoader
pypdf_loader = PyPDFLoader('attention.pdf')
pypdf = pypdf_loader.load()

print(pypdf)
print('PymufPdf Loader ..............................')
pymupdf_loader = PyMuPDFLoader('attention.pdf')
pymupdf = pymupdf_loader.load()

print(pymupdf)
