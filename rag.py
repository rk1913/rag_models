from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI,GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough,
)
load_dotenv()

llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash")
embedding = GoogleGenerativeAIEmbeddings(model = "models/gemini-embedding-001")
vector_store = Chroma(persist_directory = "chroma_db",
embedding_function = embedding)
retriever = vector_store.as_retriever(search_kwargs = {"k":3})
parser = StrOutputParser()

def format_doc(docs):
    return"\n\n".join(doc.page_content
    for doc in docs)

parallel = RunnableParallel(context = retriever | RunnableLambda(format_doc),
question = RunnablePassthrough())    


prompt = ChatPromptTemplate.from_template("""
you are jarvis.
Answer ONLY from the provided context.

If the answer is not present in the context, reply:

"I don't know based on the provided documents."

Context:
{context}

Question:
{question}
""")

chain = parallel|prompt|llm|parser

