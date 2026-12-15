
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser
from langchain.chat_models import init_chat_model

load_dotenv()

# Initialize Model
model = init_chat_model(
    "google_genai:gemini-3.5-flash-lite"
)

# Pydantic Model
class Movie(BaseModel):
    title: str
    release_year: Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating: Optional[float] = None
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Extract movie information from the paragraph.

    {format_instructions}
    """),
    ("human", "{paragraph}")
])

# Streamlit UI
st.set_page_config(
    page_title="CineSage",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 CineSage")
st.subheader("Movie Information Extractor")

st.divider()

para = st.text_area(
    "Enter Movie Paragraph",
    placeholder="Enter your movie description here...",
    height=200
)

if st.button("Extract Movie Information", use_container_width=True):

    if para.strip():

        with st.spinner("Extracting movie information..."):

            try:
                final_prompt = prompt.invoke({
                    "paragraph": para,
                    "format_instructions": parser.get_format_instructions()
                })

                response = model.invoke(final_prompt)

                movie_data = parser.parse(response.text)

                st.divider()
                st.subheader("Extracted Movie Information")

                st.markdown(f"### 🎥 {movie_data.title}")

                col1, col2 = st.columns(2)

                with col1:
                    st.write("**Release Year**")
                    st.write(movie_data.release_year or "Not available")

                with col2:
                    st.write("**Rating**")
                    st.write(movie_data.rating or "Not available")

                st.write("**Genre**")
                st.write(", ".join(movie_data.genre) if movie_data.genre else "Not available")

                st.write("**Director**")
                st.write(movie_data.director or "Not available")

                st.write("**Cast**")
                st.write(", ".join(movie_data.cast) if movie_data.cast else "Not available")

                st.write("**Summary**")
                st.write(movie_data.summary)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a movie paragraph.")

st.divider()
st.caption("CineSage | Movie Information Extraction")
