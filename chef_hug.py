from .llm import load_llm
from .web_search import search_recipes
from .prompt import chef_prompt
from langchain.agents import create_agent
from langchain.messages import HumanMessage , AIMessage
from langgraph.checkpoint.memory import InMemorySaver

def run_chef(ingredient: str):
    # Load model
    llm = load_llm()

    system_promptq = chef_prompt()
    agent = create_agent(
        model = llm,
        tools = [search_recipes],
        checkpointer = InMemorySaver(),
        system_prompt = system_promptq
    )
    
  

    # Construct messages
    question = HumanMessage(content =ingredient)
    config = {'configurable' :{'thread_id' : "1"}}

    # Invoke model
    response = agent.invoke(
        {'messages' : [question]},
        config

    )

    return response['messages'][-1].content
