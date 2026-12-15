
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="CineSage - Information Extractor",
    page_icon="🎬",
    layout="centered"
)

# Initialize model
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite"
)

# Prompt Template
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

# Create chain
chain = prompt | model

# ---------------- STREAMLIT UI ----------------

st.title("🎬 CineSage")
st.markdown("##### Intelligent Information Extraction")
st.markdown(
    "Extract meaningful information and generate quick summaries from any paragraph."
)

st.divider()

# Paragraph input
paragraph = st.text_area(
    "Enter your paragraph",
    placeholder="Paste your paragraph here...",
    height=220
)

# Extract button
if st.button("Extract Information", use_container_width=True):

    if paragraph.strip():

        with st.spinner("Analyzing your paragraph..."):

            try:
                response = chain.invoke({
                    "text": paragraph
                })

                st.divider()
                st.subheader("Extracted Information")

                st.markdown(response.content)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a paragraph first.")

st.divider()

st.caption("CineSage | AI-Powered Information Extraction")
