import json
from typing import List

from langchain_core.messages import HumanMessage, AIMessage

from coach.core.config import settings


async def get_amount_of_docs() -> int:
    files = settings.OPENAI_CLIENT.vector_stores.files.list(
        vector_store_id=settings.VS_ID
    )
    return len([file async for file in files])



def get_last_5_messages(channel_id: str) -> List:
    collection = settings.MONGO_CLIENT["coach"]["messages"]

    cursor = collection.find(
        {"sessionId": channel_id}
    ).sort("_id", -1).limit(100)

    human_messages = []
    ai_messages = []

    for doc in cursor:
        raw = doc.get("History")
        if not raw:
            continue

        try:
            parsed = json.loads(raw)
            msg_type = parsed.get("type")
            content = parsed.get("data", {}).get("content", "")

            if msg_type == "human" and len(human_messages) < 5:
                human_messages.append(HumanMessage(content=content))
            elif msg_type == "ai" and len(ai_messages) < 5:
                ai_messages.append(AIMessage(content=content))

            if len(human_messages) == 5 and len(ai_messages) == 5:
                break

        except (json.JSONDecodeError, KeyError):
            continue

    human_messages.reverse()
    ai_messages.reverse()

    mixed = []
    for i in range(max(len(human_messages), len(ai_messages))):
        if i < len(human_messages):
            mixed.append(human_messages[i])
        if i < len(ai_messages):
            mixed.append(ai_messages[i])

    return mixed



