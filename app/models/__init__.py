# app/models/__init__.py

# === AI 模块 ===  <-- 在这里添加新的导入
from app.models.ai.ai_config import (
    SecureCredential,
    AIProvider,
    Tool,
)
from app.models.ai.rag import (
    KnowledgeBase,
    Document,
)
from app.models.ai.history import (
    Conversation,
    Message,
)


# === 用户模块 ===
from app.models.users.user import (
    User,
    UserAuth,
    # UserSavedRecipe,
    UserAIHistory,
    UserFeedback,
    UserLoginLog,
    Role,
    Permission,
    UserRole,
    RolePermission,
)




