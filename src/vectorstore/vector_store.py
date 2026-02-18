""" Vector store module for document embedding and retrieval"""

from typing import List
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain.schema import Document

class VectorStore:
    """Manages vector store application"""
    def __init__(self):
        self.embedding=OpenAIEmbeddings()
        self.vectorstore=None
        self.retirever=None

      
    def create_retriever(self,documents:List[Document]):
        """Create vector store from documents
        
        Args:
            documents: List of documents to embed
        """
        self.vectorstore=FAISS.from_documents(documents,self.embedding)
        self.retriever=self.vectorstore.as_retriever()


    def get_retriever(self):
        """Get the retriever instance
         returns:
            retriever instance
           """
        
        if self.retriever is None:
            raise ValueError("Vector store not initialized. Call create_vectorstore first.")
        return self.retriever

    def retriever(self,query:str,k:int=4)->List[Document]:
        """
        Retriever relevant documents for a query

        Args:
            query:Search query
            k:Number of documents to retrieve

        returns:
        List of relevnat documents
        """
        if self.retriever is None:
            raise ValueError("Vector store not initialized.Call create_vector_store first.")
        return self.retriever.invoke(query)
    