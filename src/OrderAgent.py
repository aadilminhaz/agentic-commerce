from langchain.chat_models import init_chat_model
from langchain.agents import create_agent, AgentState
from langgraph.checkpoint.memory import InMemorySaver
from src.ProductTool import fetchProducts
from src.agent_config.agent_prompt import ORDER_AGENT_SYSTEM_PROMPT



import os
from dotenv import load_dotenv


load_dotenv()

##LANGSMITH config
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"

#Define the tools
configured_tools = [fetchProducts]

#Define the model
model = init_chat_model(
    "ollama:llama3.2",
    temperature=0.5,
    timeout=300,
    max_tokens=2000
)

gemini_model = init_chat_model(
    model="google_genai:gemini-2.5-flash-lite",
    temperature=0.5
)

#Define the model memory
# In production, this should be in persisted in Redis or Postgres
checkpointer = InMemorySaver()


#Define the SystemPrompt
order_agent = create_agent(
    model=model,
    #model=gemini_model,
    tools = configured_tools,
    system_prompt=ORDER_AGENT_SYSTEM_PROMPT,
    checkpointer=checkpointer
)


##Invoke the agent and test
"""
agent_result = order_agent.invoke(
    {"messages": [{"role": "user", "content": "I want to buy PS5"}]},
    config={"configurable": {"thread_id": "order_buy_01"}},
)
"""
#print(agent_result["messages"][-1].content_blocks)
#print(agent_result["messages"][2].content_blocks)

def inference_order_agent(query: str) -> str:
    agent_result = order_agent.invoke(
        {"messages": [{"role": "user", "content": {query}}]},
        config={"configurable": {"thread_id": "order_buy_01"}},
    )
    print(agent_result)
    return agent_result["messages"][2].content_blocks
