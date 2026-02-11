"""Document processing module for loading and splitting documents """

from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.schema import Document

from typing import List,Union
from pathlib import Path
from langchain_community.document_loaders import (
    WebBaseLoader,
    PyPDFLoader,
    TextLoader,
    PyPDFDirectoryLoader
)


class DocumentPreprocessor:
    """Handle document loading and processing"""

    Args: