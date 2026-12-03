# Multi-Agent AI Research Assistant

Multi-Agent AI Research Assistant is an AI-powered application that automates web-based research using specialized AI agents. It searches the web, extracts relevant information, generates structured research reports, and evaluates the generated content using a critic agent.

Built with Python, LangChain, Groq, Tavily, FastAPI, and Node.js, the application combines an AI-powered backend with a web-based interface to simplify the research process.

## Features

**Query Classification:** Identifies whether a query is general or research-related.
**Web Search Agent**: Retrieves relevant information from the internet using Tavily.
**Reader Agent:** Extracts useful information from selected web pages.
**Writer Agent:** Generates structured research reports using an LLM.
**Critic Agent:** Evaluates generated reports and provides feedback, strengths, and improvement suggestions.
**General AI Chat:** Handles general conversational queries using Groq.
**Web Interface:** Provides an interface for submitting queries and viewing research results.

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
