from langchain_community.document_loaders import DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema import Document

DATA_PATH = "data/books"

def load_documents():
    #this DirectoryLoader loads all markdown files in the specified directory, glob is used to filter files by extension
    loader = DirectoryLoader(DATA_PATH, glob = "*.md")
    #here we load the documents from the specified directory
    documents = loader.load()
    return documents

def split_text(documents: list[Document]):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(documents)} documents into {len(chunks)} chunks")
    if len(chunks) > 10:
        document = chunks[10]
        print(document.page_content)
        print(document.metadata)
    else:
        print("Less than 11 chunks were created.")
    return chunks

#why document is not defined here? : ans : because it is defined inside the function split_text, it is not accessible outside of it. how to fix it? : ans : return document from the function split_text and assign it to a variable when calling the function. how to do that? : ans : return document from the function split_text and assign it to a variable when calling the function.
#where to call the split_text function? : ans : after loading the documents, call the split_text function and pass the loaded documents as an argument. how to do that? : ans : call the split_text function after loading the documents and pass the loaded documents as an argument.
#write the code to call the split_text function after loading the documents and pass the loaded documents as an argument. : ans :

if __name__ == "__main__":
    documents = load_documents()
    chunks = split_text(documents)