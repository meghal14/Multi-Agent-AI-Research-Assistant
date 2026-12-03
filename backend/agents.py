from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tool import scrap_url, web_search
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain.messages import ToolMessage, AIMessage, HumanMessage

load_dotenv()

llm = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature=0,
    max_tokens=None
)


#agent1
def built_search_agent():
    return create_agent(
        model = llm,
        tools = [web_search]
    )

#agent2
def built_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrap_url]
    )


#writer chain
writer_prompt = PromptTemplate.from_template("""
You are an expert research writer. Write a clear, structured and insightful research report.

Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional.
Do not invent facts or sources.
""")


writer_chain = writer_prompt | llm | StrOutputParser()


#creater chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

Suggestions:
- ...
- ...

Be objective, factual and constructive.
""")
])

critic_chain = critic_prompt | llm | StrOutputParser()