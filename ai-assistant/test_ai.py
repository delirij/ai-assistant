from app.services.agent_dispatcher import dispatch_query

if __name__ == "__main__":
    print("🤖 Ассистент готов. Задайте вопрос (или напишите 'exit'):\n")
    while True:
        question = input("Вы: ")
        if question.lower() == 'exit':
            break
        print("Анализирую...")
        answer = dispatch_query(question)
        print(f"\nАссистент: {answer}\n{'-'*40}\n")