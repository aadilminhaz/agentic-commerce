from pydantic import BaseModel
from pydantic import Field

class InferInput(BaseModel):
    userId: str = Field(..., description="Unique user identifier")
    sessionId: str = Field(..., description="Unique sessionId to manage the session of the chat with the agent")
    input: str = Field(..., description="User input to the agent")


class InferResponse(BaseModel):
    userId: str = Field(..., description="Unique user identifier")
    sessionId: str = Field(..., description="Unique sessionId to manage the session of the chat with the agent")
    response: str = Field(..., description="Response for the agent")
    data: list = Field(..., desctiption="Search product list")
