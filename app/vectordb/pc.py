import os
import pinecone
from dotenv import load_dotenv
from langchain_pinecone import PineconeVectorStore
from langchain_huggingface.embeddings import HuggingFaceEmbeddings

load_dotenv()

#pinecone api key
if not os.environ.get("PINECONE_API_KEY"):
    raise ValueError("PINECONE_API_KEY environment variable is not set")

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

#index name
PINECONE_INDEX_NAME = None

#setting index name
if not os.environ.get("PINECONE_INDEX_NAME"):
    PINECONE_INDEX_NAME = "terminal"
else:
    PINECONE_INDEX_NAME = os.environ.get("PINECONE_INDEX_NAME")

# Initialize pinecone_INDEX
pc = pinecone.Pinecone(api_key=PINECONE_API_KEY)

'''Creating index if not existed'''
if not pc.has_index(name=PINECONE_INDEX_NAME):
    pc.create_index(name=PINECONE_INDEX_NAME,dimension=1024,metric="cosine",spec=pinecone.ServerlessSpec(cloud="aws", region="us-east-1"),deletion_protection="disabled")

# Embedding model 
embedding_model = HuggingFaceEmbeddings(model_name="BAAI/bge-m3")

# Vector store
Vector_store:PineconeVectorStore = PineconeVectorStore.from_existing_index(index_name=PINECONE_INDEX_NAME, embedding=embedding_model)

