from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    thinking_budget=0,
    max_output_tokens=200,
    max_retries=0,
    timeout=20
)

messages=[
    ("system:You are python teacher. use simple english"),
    ("human:what is python variable")
]

response=model.invoke(
    "Expalin python variables in  one sentences."
)
parser=StrOutputParser()
answer=parser.invoke(response)
print(answer)
print(type(answer))