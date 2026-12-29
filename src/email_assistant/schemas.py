from pydantic import BaseModel, Field
from typing_extensions import TypedDict, Literal
from langgraph.graph import MessagesState

class RouterSchema(BaseModel):
    """分析未讀郵件，依內容決定處理方式。"""

    reasoning: str = Field(
        description="依序說明判斷此分類的依據。"
    )
    classification: Literal["ignore", "respond", "notify"] = Field(
        description="郵件分類。ignore 表示可略過，notify 表示資訊重要且無須回覆，"
        "respond 表示需要回覆。",
    )

class StateInput(TypedDict):
    # This is the input to the state
    email_input: dict

class State(MessagesState):
    # This state class has the messages key build in
    email_input: dict
    classification_decision: Literal["ignore", "respond", "notify"]

class EmailData(TypedDict):
    id: str
    thread_id: str
    from_email: str
    subject: str
    page_content: str
    send_time: str
    to_email: str

class UserPreferences(BaseModel):
    """依使用者回饋更新的偏好設定。"""
    chain_of_thought: str = Field(description="說明哪些使用者偏好需要新增或更新，以及判斷依據。")
    user_preferences: str = Field(description="更新後的完整使用者偏好。")
