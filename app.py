Dependencies to be imported
import streamlit as st
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_community.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.chains import RetrievalQA
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate



## set the title of the app
st.title("PDF chatbot")