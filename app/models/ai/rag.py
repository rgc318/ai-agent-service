# app/models/ai/rag.py

from typing import List, Optional
from uuid import UUID

from sqlmodel import Field, Relationship, JSON, Column
from sqlalchemy.orm import declared_attr

from app.models.base.base_model import BaseModel
from app.models.ai.ai_config import AIProvider  # 引入AIProvider
from app.models._model_utils.vector import VectorDB  # 引入我们定义的Vector类型


class KnowledgeBase(BaseModel, table=True):
    """知识库定义"""
    name: str = Field(..., description="知识库的唯一名称")
    description: Optional[str] = Field(default=None, description="知识库的详细描述")

    # 指定用于该知识库的嵌入模型
    embedding_provider_id: Optional[UUID] = Field(default=None, foreign_key="ai_provider.id")
    embedding_provider: Optional["AIProvider"] = Relationship(
        back_populates="knowledge_bases",
        sa_relationship_kwargs={
            "primaryjoin": "and_(KnowledgeBase.embedding_provider_id == AIProvider.id, AIProvider.is_deleted == False)"
        }
    )
    documents: List["Document"] = Relationship(
        back_populates="knowledge_base",
        sa_relationship_kwargs={
            # primaryjoin 用在关系的 "多" -> "一" 端
            # 在 "一" -> "多" 端，我们同样可以使用 primaryjoin 来定义连接条件
            "primaryjoin": "and_(KnowledgeBase.id == Document.knowledge_base_id, Document.is_deleted == False)",
            # 通常还需要 order_by
            "order_by": "Document.created_at"
        }
    )

    @declared_attr
    def __table_args__(cls):
        return cls.soft_unique_index(cls.__tablename__, "name")


class Document(BaseModel, table=True):
    """存储被向量化的文档块(chunk)"""
    knowledge_base_id: UUID = Field(foreign_key="knowledge_base.id")
    knowledge_base: KnowledgeBase = Relationship(back_populates="documents")

    content: str = Field(..., description="文档块的原始文本内容")
    doc_metadata: dict = Field(default={}, sa_column=Column(JSON),
                           description="元数据, e.g., {'source': 'file.pdf', 'page': 2}")

    # 文本内容的向量表示
    embedding: Optional[List[float]] = Field(default=None, sa_column=VectorDB)

    # 可以在embedding列上创建索引以加速查询
    # __table_args__ = (
    #     Index("ix_document_embedding", "embedding", postgresql_using="hnsw"),
    # )
