from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite"
)
print("-----------------WELCOME TYPE 0 TO EXIT THE APPLICATION-----------------")
message = [

]
while True:
    
    prompt = input("Enter your prompt: ")
    message.append(prompt)
    if prompt == "0":
        print("Exiting the application...")
        break     
    response = model.invoke(prompt)
    

    print("Bot:", response.content)
    message.append(response.content)

    # History of the conversation is stored in the message list, which can be used for context in future prompts if needed.
    