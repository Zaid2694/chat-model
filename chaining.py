from langchain_core.runnables import RunnableLambda

def clean_quest(question):
    return question.strip().lower()

def add_prefix(question):
    return "Student asked: " + question

s1 = RunnableLambda(clean_quest)
s2 = RunnableLambda(add_prefix)

chain = s1 | s2


result = chain.invoke(" WHAT IS PYTHON?   ")
print(result) 