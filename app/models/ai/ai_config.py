# app/models/ai/ai_config.py

from typing import Optional, List
from uuid import UUID
import json

from sqlmodel import Field, Relationship, JSON, Column
from sqlalchemy.orm import declared_attr

from app.models.base.base_model import BaseModel
from app.models.users.user import User  # 假设User模型位置


# --- 凭证管理 ---
class SecureCredential(BaseModel, table=True):
    """用于安全地存储API Key等凭证信息"""
    name: str = Field(..., description="凭证的可读名称，如 'OpenAI Key for GPT-4o'")
    # 实际项目中，这里应该是加密后的字符串，或者存储在Vault等外部系统中的引用
    encrypted_key: str = Field(..., description="加密后的凭证内容")

    # 一个凭证可以被多个AI Provider使用
    ai_providers: List["AIProvider"] = Relationship(back_populates="credential")

    @declared_attr
    def __table_args__(cls):
        return cls.soft_unique_index(cls.__tablename__, "name")


# --- AI模型提供商 ---
class AIProvider(BaseModel, table=True):
    """动态管理AI模型列表"""
    provider_name: str = Field(..., description="提供商的唯一标识符, e.g., 'openai_gpt4o'")
    provider_type: str = Field(..., description="提供商类型, e.g., 'openai', 'anthropic', 'open_source'")
    model_name: str = Field(..., description="模型的具体名称, e.g., 'gpt-4o'")

    api_base_url: Optional[str] = Field(default=None, description="API的基地址")

    credential_id: Optional[UUID] = Field(default=None, foreign_key="secure_credential.id")
    credential: Optional[SecureCredential] = Relationship(back_populates="ai_providers")

    is_default_chat: bool = Field(default=False, description="是否为默认的对话模型")
    is_default_embedding: bool = Field(default=False, description="是否为默认的嵌入模型")
    is_enabled: bool = Field(default=True, description="是否启用该模型")

    # 一个Provider可以用于多个知识库
    knowledge_bases: List["KnowledgeBase"] = Relationship(back_populates="embedding_provider")

    @declared_attr
    def __table_args__(cls):
        return cls.soft_unique_index(cls.__tablename__, "provider_name")


# --- 工具/插件 ---
class Tool(BaseModel, table=True):
    """注册Agent可以使用的工具"""
    tool_name: str = Field(..., description="工具的唯一代码, e.g., 'get_weather'")
    name: str = Field(..., description="工具的人类可读名称, e.g., '获取天气'")
    description: str = Field(..., description="给LLM看的详细描述，说明工具能做什么、何时使用")

    # 使用JSONB存储工具参数的JSON Schema，非常灵活
    parameters_schema: dict = Field(default={}, sa_column=Column(JSON), description="工具输入参数的JSON Schema")

    is_enabled: bool = Field(default=True, description="是否启用该工具")

    @declared_attr
    def __table_args__(cls):
        return cls.soft_unique_index(cls.__tablename__, "tool_name")
