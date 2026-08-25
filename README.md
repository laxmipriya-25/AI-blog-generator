# ✍️ AI Blog Generator

A beginner-friendly AI application that generates structured blog posts from a topic.

The project uses:

- Python
- Streamlit
- OpenAI API
- python-dotenv

## Features

- Generate a blog from any topic
- Choose writing tone
- Choose approximate length
- Choose target audience
- Optionally include an introduction and conclusion
- Display the generated Markdown
- Download the result as a `.md` file
- Keep the API key in `.env` instead of hard-coding it

## Project structure

```text
ai-blog-generator/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 1. Clone or download the project

After creating your GitHub repository, clone it locally:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ai-blog-generator
```

## 2. Create a virtual environment

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Add your API key

Copy `.env.example` to `.env`.

Then put your API key in:

```text
OPENAI_API_KEY=your_api_key_here
```

Do NOT commit `.env` to GitHub.

The `.gitignore` file already excludes it.

## 5. Run the application

```bash
streamlit run app.py
```

Your browser should open the Streamlit application.

## How it works

```text
User enters topic
       ↓
Streamlit collects settings
       ↓
Python builds the prompt
       ↓
OpenAI Responses API
       ↓
Generated blog
       ↓
Display + Markdown download
```

## Example

Topic:

```text
How artificial intelligence is changing education
```

The application sends the topic plus the selected tone, audience, and length to the model and displays the generated article.

## Important security note

Never put an API key directly inside `app.py` or upload a `.env` file to GitHub.

If an API key is accidentally exposed, revoke/rotate it immediately.

## Possible future improvements

- Add blog title generation
- Add SEO keywords
- Add article outline generation
- Add export to PDF
- Add blog history using SQLite
- Add user authentication
- Add multiple LLM providers
- Add a citation/research workflow
