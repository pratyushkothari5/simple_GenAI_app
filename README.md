# LangChain + Ollama Streamlit Demo

A small Streamlit app that sends a question to the locally running Llama 3.1 model through LangChain and displays the response. LangSmith tracing can be enabled optionally.

## Requirements

- Python 3.9 or later
- [Ollama](https://ollama.com/) installed and running
- The `llama3.1` model downloaded in Ollama

## Setup

Install the Python dependencies:

```powershell
python -m pip install streamlit python-dotenv langchain-community langchain-core
```

Download the model:

```powershell
ollama pull llama3.1
```

The app currently loads environment variables from `D:\GenAiCourse\.env`. Create that file if needed. LangSmith is optional:

```dotenv
LANGSMITH_API_KEY=your-langsmith-api-key
LANGSMITH_PROJECT=my-first-project
```

Do not commit real API keys or other secrets.

## Run

From the directory containing `app.py`:

```powershell
streamlit run app.py
```

Open the local URL printed by Streamlit, enter a question, and the app will display the model response.
