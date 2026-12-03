from agents import built_reader_agent, built_search_agent, writer_chain, critic_chain

from classifier import classify_query
from langchain_groq import ChatGroq

llm = ChatGroq(
    model = "openai/gpt-oss-20b",
    temperature=0,
    max_tokens=None
)

def run_research_pipeline(topic:str)->dict:
    state = {}

    print("\n"+"="*50)

    #search agent st1
    search_agent = built_search_agent()
    
    search_result = search_agent.invoke({
        "messages": [{"role": "user", "content": f"sind detailed information about {topic}"}]
    })
   
    state["search_results"] = search_result['messages'][-1].content
    print("\n search result", state["search_results"])

    print("\n"+"="*50)

    #reader agent st2
    reader_agent = built_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [{"role":"user",
                       "content":f"""Based on the following search results about '{topic}',
                       pick the most relevant URL and scrape its content.
                       Search Results:{state['search_results'][:800]} """}]
    })

    state["reader_results"] = reader_result['messages'][-1].content
    print("\n reader result", state["reader_results"])


    print("\n"+"="*50)
    print("writer is drafting report")
    print("="*50)

    research_combained = (
        f"SEARCH RESULT: {state['search_results']}"
        f"READER RESULT: {state['reader_results']}"
    )

    state["report"] = writer_chain.invoke({
        "topic":topic,
        "research": research_combained
    })

    print("\n final Report is: ",state["report"])


    #critic report
    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    return state



if __name__  == "__main__":
    topic = input("\n Enter your Topic: ")
    intent = classify_query(topic)
    if intent == "GENERAL": #direct llm call
        response = llm.invoke(topic)
        print(response.content)

    elif intent == "RESEARCH":
    # Execute your existing research pipeline
        run_research_pipeline(topic)
