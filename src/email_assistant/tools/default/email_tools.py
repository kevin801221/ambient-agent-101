from typing import Literal
from pydantic import BaseModel
from langchain_core.tools import tool

@tool
def write_email(to: str, subject: str, content: str) -> str:
    """撰寫並寄出郵件。"""
    # Placeholder response - in real app would send email
    return f"已寄信給 {to}。主旨：{subject}。內容：{content}"

@tool
def triage_email(category: Literal["ignore", "notify", "respond"]) -> str:
    """將郵件分類為 ignore（略過）、notify（知會）或 respond（回覆）。"""
    return f"郵件分類：{category}"

@tool
class Done(BaseModel):
    """郵件已寄出，工作完成。"""
    done: bool

@tool
class Question(BaseModel):
      """向使用者提問，以取得完成工作所需的資訊。"""
      content: str
