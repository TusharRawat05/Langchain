from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding=OpenAIEmbeddings(model="text-embedding-3-large",dimensions=32)

documents=[
    "delhi is capital of india",
    "kolakata in capital of westBengal",
    "paris is the capital of france"
]

result=embedding.embed_documents(documents)

print(str(result))
