# Multi-Agent AI Research Assistant

An AI-powered research assistant that uses multiple AI agents to search the web, read relevant content, generate detailed research reports, and evaluate the generated reports.

## Features

- **Query Classification:** Classifies user queries into General and Research categories.
- **General AI Chat:** Answers normal conversational queries using Groq LLM.
- **Web Search:** Searches the internet using Tavily.
- **Reader Agent:** Extracts relevant information from web pages.
- **Writer Agent:** Generates structured research reports.
- **Critic Agent:** Reviews and evaluates generated reports.
- **Web Interface:** Simple chatbot and research report interface.

## Tech Stack

**AI & Backend**
- Python
- LangChain
- Groq LLM
- Tavily
- FastAPI

**Frontend**
- Node.js
- Express.js
- EJS
- HTML
- CSS
- JavaScript

## Project Structure

```text
Multi Agent Project/
│
├── backend/
│   ├── agents.py
│   ├── classifier.py
│   ├── pipeline.py
│   ├── server.py
│   ├── tool.py
│   ├── requirement.txt
│   └── .env
│
├── frontend/
│   ├── views/
│   ├── app.js
│   ├── package.json
│   └── .env
│
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
cd Multi-Agent-AI-Research-Assistant
```

### 2. Backend Setup

```bash
cd backend

python -m venv .venv
```

Activate virtual environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirement.txt
```

Create a `.env` file and add your API keys:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Start the backend:

```bash
python -m uvicorn server:app --reload --port 8000
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend

npm install
```

Start the frontend:

```bash
node app.js
```

Open your browser:

```text
http://localhost:3000
```

## How It Works

```text
        User Query
             |
      Query Classifier
             |
       --------------
       |            |
    GENERAL       RESEARCH
       |            |
    Groq LLM    Search Agent
                    |
                Reader Agent
                    |
                Writer Agent
                    |
                Critic Agent
                    |
               Final Report
```

## Future Improvements

- Chat history management
- Streaming AI responses
- PDF report downloads
- Improved research accuracy
- User authentication

## Author

**Meghal Ramteke**

B.Tech Artificial Intelligence Student

GitHub: https://github.com/meghal14
```

**Note:** Replace `YOUR_REPOSITORY_URL` with your actual GitHub repository URL. Keep your actual API keys only in `.env`, never in GitHub.
