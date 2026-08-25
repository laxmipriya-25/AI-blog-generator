import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(
    page_title="AI Blog Generator",
    page_icon="✍️",
    layout="wide",
)

st.title("✍️ AI Blog Generator")
st.caption("Generate a structured blog post from a topic using an LLM.")

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-5.6-luna")

if not api_key:
    st.error(
        "OPENAI_API_KEY is missing. Create a .env file from .env.example "
        "and add your API key."
    )
    st.stop()

client = OpenAI(api_key=api_key)

with st.sidebar:
    st.header("Blog settings")

    tone = st.selectbox(
        "Tone",
        ["Professional", "Friendly", "Educational", "Conversational", "Technical"],
    )

    length = st.selectbox(
        "Length",
        ["Short (~500 words)", "Medium (~800 words)", "Long (~1200 words)"],
        index=1,
    )

    audience = st.text_input(
        "Target audience",
        value="college students and beginners",
    )

    include_intro = st.checkbox("Include introduction", value=True)
    include_conclusion = st.checkbox("Include conclusion", value=True)

topic = st.text_input(
    "Blog topic",
    placeholder="e.g. How Generative AI is changing software development",
)

generate = st.button("Generate Blog", type="primary", use_container_width=True)

if generate:
    if not topic.strip():
        st.warning("Please enter a topic first.")
        st.stop()

    word_count = {
        "Short (~500 words)": "around 500 words",
        "Medium (~800 words)": "around 800 words",
        "Long (~1200 words)": "around 1200 words",
    }[length]

    sections = []
    if include_intro:
        sections.append("an introduction")
    sections.append("clear sections with useful headings")
    if include_conclusion:
        sections.append("a concise conclusion")

    prompt = f"""
Write a high-quality blog post about: "{topic.strip()}"

Requirements:
- Tone: {tone}
- Target audience: {audience}
- Length: {word_count}
- Include {", ".join(sections)}.
- Use Markdown headings.
- Explain concepts clearly and avoid unnecessary repetition.
- Do not invent statistics, studies, quotations, or sources.
- Do not mention these instructions in the article.
"""

    with st.spinner("Generating your blog..."):
        try:
            response = client.responses.create(
                model=model,
                input=prompt,
            )
            blog = response.output_text.strip()

        except Exception as exc:
            st.error(f"API request failed: {exc}")
            st.stop()

    st.success("Blog generated successfully!")

    st.markdown(blog)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"blog_{timestamp}.md"

    st.download_button(
        label="Download as Markdown",
        data=blog,
        file_name=filename,
        mime="text/markdown",
        use_container_width=True,
    )
