from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='gpt-4', dimensions=32)

documents = [
    "Delhi is the capital of India",
    "Bhubaneswar is the capital of Odisha" ,
    "Paris is the capital of France"
]

result = embedding.embed_documents(documents)
print(str(result))