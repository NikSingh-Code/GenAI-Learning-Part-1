from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, SystemMessage , HumanMessage

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite"
)
print("-----------------WELCOME TYPE 0 TO EXIT THE APPLICATION-----------------")

print("Chose your AI mode")
print("press 1 for angry mode")
print("press 2 for funny mode")
print("press 3 for sad mode")

choice = int(input("Enter your choice: "))

if choice == 1:
    mode = "you are an angry ai agent"
elif choice == 2:
    mode = "you are a funny ai agent"
elif choice == 3:
    mode = "you are a sad ai agent"

message = [
SystemMessage(content = mode)

]
while True:
    
    prompt = input("Enter your prompt: ")
    message.append(HumanMessage(content = prompt))
    if prompt == "0":
        print("Exiting the application...")
        break     
    response = model.invoke(prompt)
    

    print("Bot:", response.content)
    message.append(AIMessage(content = response.content))


print(message)