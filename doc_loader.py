from langchain_community.document_loaders import TextLoader
loader = TextLoader(
    r"chat-model\academy_faq.txt", encoding="utf-8"
    )
documents=loader.load()
print(documents[0].metadata)
print(documents[0].page_content)