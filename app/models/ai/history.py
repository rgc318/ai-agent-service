# app/models/ai/history.py

from typing import List, Optional
from uuid import UUID
from enum import Enum

from sqlmodel import Field, Relationship, JSON, Column

from app.models.base.base_model import BaseModel
from app.models.users.user import User


class Conversation(BaseModel, table=True):
    """一个完整的对话会话"""
    user_id: UUID = Field(foreign_key="user.id")
    user: User = Relationship()

    title: str = Field(default="New Chat", description="对话标题，可由首轮提问或AI总结生成")

    messages: List["Message"] = Relationship(back_populates="conversation")


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"
    TOOL = "tool"


class Message(BaseModel, table=True):
    """对话中的一条消息"""
    conversation_id: UUID = Field(foreign_key="conversation.id")
    conversation: Conversation = Relationship(back_populates="messages")

    role: MessageRole = Field(..., description="消息的角色")
    content: Optional[str] = Field(default=None, description="消息的文本内容")

    # 用于支持Tool Using
    tool_calls: Optional[dict] = Field(default=None, sa_column=Column(JSON), description="AI发起的工具调用请求")
    tool_call_id: Optional[str] = Field(default=None, index=True, description="当role为tool时，关联的tool_calls中的ID")

    # 可以在这里添加更多字段，如token消耗、响应时间等用于分析
