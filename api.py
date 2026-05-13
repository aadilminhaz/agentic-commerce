#!/usr/bin/env python
"""A server for the chain above."""

from fastapi import FastAPI
from langserve import add_routes

from src.OrderAgent import inference_order_agent
from src.OrderAgent import order_agent
from src.entity.AgentModels import InferInput, InferResponse

app = FastAPI(title="Order Agent Inference App")



#add_routes(app, order_agent, path="/infer")
#add_routes(app, order_agent, path="/infer")
"""
@app.post("/infer")
def inference_order_agent_2(userInput: InferInput) -> InferResponse:
    print(f"Request received : {userInput}")
    agent_result = order_agent.invoke(
        {"messages": [{"role": "user", "content": {userInput.input}}]},
        config={"configurable": {"thread_id": "order_buy_02"}},
    )
    print(agent_result["messages"][2].content_blocks)
    

    return agent_result["messages"][2].content_blocks
"""

@app.post("/infer", response_model=InferResponse)
def inference_order_agent_2(userInput: InferInput) -> InferResponse:
    print(f"Agent Inference Request received : {userInput}")

    agent_result = order_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": userInput.input 
                }
            ]
        },
        config={"configurable": {"thread_id": userInput.sessionId}},
    )

    print(f"Response : {agent_result}")

    # Safer: take last message instead of hardcoding index
    last_message = agent_result["messages"][-1]

    # Extract response text
    response_text = ""
    data = []

    if hasattr(last_message, "content_blocks"):
        for block in last_message.content_blocks:
            if block.get("type") == "text":
                response_text += block.get("text", "")
                data.append(block)
            else:
                # capture structured/tool outputs as data
                data.append(block)

    print("Response text:", response_text)
    print("Data blocks:", data)

    return InferResponse(
        userId=userInput.userId,
        sessionId=userInput.sessionId,
        response=response_text,
        data=data
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)