import os
import sqlite3
from dotenv import load_dotenv

from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext

from vanna.integrations.google import GeminiLlmService
from vanna.integrations.local.agent_memory import DemoAgentMemory

load_dotenv()


# 👤 User resolver
class DefaultUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        return User(id="default_user")


def get_agent():
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("❌ GOOGLE_API_KEY not found in .env")

    # 🧠 LLM (Gemini)
    llm = GeminiLlmService(api_key=api_key)

    # 🧰 EMPTY TOOL REGISTRY (IMPORTANT FIX)
    registry = ToolRegistry()

    # 🧠 Memory (still required by agent)
    memory = DemoAgentMemory()

    # 👤 User resolver
    user_resolver = DefaultUserResolver()

    # 🤖 Agent
    agent = Agent(
        llm_service=llm,
        tool_registry=registry,
        user_resolver=user_resolver,
        agent_memory=memory
    )

    return agent