import asyncio
from pydantic import BaseModel
from typing import Any


class UserInfo(BaseModel):
    user_id: int
    name: str
    email: str


user_context = UserInfo(
    user_id=101, name="Muhammad samad", email="samad@example.com")


def get_user_info(context: UserInfo) -> str:
    """Return user info from local context."""
    return f"User Info -> ID: {context.user_id}, Name: {context.name}, Email: {context.email}"


async def main():
    print("✨ Welcome to Local Context CLI! Type 'exit' to quit.\n")

    while True:
        user_input = input("📝 Ask about user: ").strip().lower()
        if user_input in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        if "user" in user_input or "info" in user_input:
            response = get_user_info(user_context)
        else:
            response = "I can only provide user info. Try asking about 'user info'."

        print("\n✅ Response:")
        print(response)
        print("\n" + "-"*50 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
