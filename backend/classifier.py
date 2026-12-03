from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

def classify_query(query: str) -> str:

    prompt = f"""
    You are an intent classification assistant.

    Classify the user's query into one of these categories:

    GENERAL:
    - Greetings
    - Casual conversations
    - Thanks
    - Simple interactions

    RESEARCH:
    - Questions requiring detailed explanations
    - Factual questions
    - Technical questions
    - Current information
    - Topics requiring internet research

    User Query: {query}

    Return ONLY one word: GENERAL or RESEARCH.
    """

    response = llm.invoke(prompt)

    return response.content.strip().upper()