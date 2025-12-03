# app/models/_model_utils/vector.py (或者其他合适的位置)
from pgvector.sqlalchemy import Vector
from sqlalchemy import Column

# 假设你的 embedding 模型维度是 1536 (e.g., OpenAI text-embedding-ada-002)
# 这是一个可以根据模型配置化的值
EMBEDDING_DIM = 1536

VectorDB = Column(Vector(EMBEDDING_DIM))
