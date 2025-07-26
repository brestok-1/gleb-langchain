import asyncio

from fastapi import HTTPException

from coach.api.chat.models import ChatModel
from coach.api.chat.schemas import ChatTitleRequest

from coach.core.config import settings


async def get_chat_obj(chat_id: str) -> ChatModel:
    chat = await settings.DB_CLIENT.chats.find_one({"id": chat_id})
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    return ChatModel.from_mongo(chat)


async def create_chat_obj() -> ChatModel:
    chat = ChatModel()
    await settings.DB_CLIENT.chats.insert_one(chat.to_mongo())
    return chat


async def delete_chat_obj(chat_id: str) -> None:
    chat = await settings.DB_CLIENT.chats.find_one({"id": chat_id})
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    await settings.DB_CLIENT.chats.delete_one({"id": chat_id})


async def update_chat_obj_title(chat_id: str, chat_request: ChatTitleRequest) -> ChatModel:
    chat = await settings.DB_CLIENT.chats.find_one({"id": chat_id})
    if not chat:
        raise HTTPException(status_code=404, detail="Chat not found")
    chat = ChatModel.from_mongo(chat)
    chat.title = chat_request.title
    await settings.DB_CLIENT.chats.update_one({"id": chat_id}, {"$set": chat.to_mongo()})
    return chat


async def get_all_chats_obj(page_size: int, page_index: int) -> tuple[list[ChatModel], int]:
    skip = page_size * page_index
    objects, total_count = await asyncio.gather(
        settings.DB_CLIENT.chats
        .find({})
        .sort("_id", -1)
        .skip(skip)
        .limit(page_size)
        .to_list(length=page_size),
        settings.DB_CLIENT.chats.count_documents({}),
    )
    return objects, total_count
