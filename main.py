from rag import chain 
print("=" * 50)
print("      LANGCHAIN RAG")
print("=" * 50)

while True:
    question = input("you : ")
    if question.lower() == "exit":
        break
    answer = chain.invoke(question)
    print("\nAi:",answer)