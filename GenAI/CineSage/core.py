from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

from langchain.chat_models import init_chat_model

model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite"
)

prompt = PromptTemplate(
    template="""
    You are an intelligent text analysis and information extraction assistant.

    Analyze the given paragraph and extract useful information.

    Organize your response into:

    1. Basic Information
    - Name / Title
    - Category / Genre
    - Release Year / Date

    2. Key Details
    - Main People Involved
    - Cast / Participants
    - Director / Creator
    - Organization (if applicable)

    3. Important Information
    - Main Topic
    - Key Events
    - Important Facts
    - Major Highlights

    4. Ratings and Recognition
    - Ratings
    - Awards
    - Public Reception

    5. Quick Summary
    - Generate a concise summary in 2-3 sentences.

    6. Important Keywords
    - Extract 5-10 keywords.

    Instructions:
    - Identify the type of information from the paragraph.
    - Do not assume or invent information.
    - Skip irrelevant fields.
    - Use only the provided paragraph.
    - Keep the response clear and organized.

    Paragraph:
    {text}
    """,
    input_variables=["text"]
)

# Take dynamic input from user
paragraph = input("Enter your paragraph: ")

# Create chain
chain = prompt | model

# Generate response
response = chain.invoke({"text": paragraph})

print("\n========== EXTRACTED INFORMATION ==========\n")
print(response.content)