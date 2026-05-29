import os
from langchain_community.document_loaders import PyPDFLoader

# Show current folder
print("Current Folder:", os.getcwd())

# Show all files in folder
print("\nFiles in Folder:")
print(os.listdir())

# PDF file name
pdf_file = "LangChain Campusx.pdf"

# Check if file exists
if os.path.isfile(pdf_file):

    # Load PDF
    loader = PyPDFLoader(pdf_file)

    docs = loader.load()

    # Print total pages
    print("\nTotal Pages:", len(docs))

    # Print first page content
    print("\nFirst Page Content:\n")
    print(docs[0].page_content)

else:
    print(f"\nERROR: '{pdf_file}' not found.")
    print("Check the exact PDF filename from the list above.")

    print(len(pdf_file))

