from langchain_core.runnables import RunnableLambda

def clean_ques(question):
    return question.strip().lower()

cleaner=RunnableLambda(clean_ques)


result=cleaner.invoke( " CAN I LEARN PYTHON     ")
print(result)