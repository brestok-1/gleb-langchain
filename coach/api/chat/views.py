from typing import Optional

from fastapi import Query

from coach.api.chat import chat_router
from coach.api.chat.db_requests import (get_chat_obj,
                                           delete_chat_obj,
                                           update_chat_obj_title,
                                           create_chat_obj,
                                           get_all_chats_obj)
from coach.api.chat.dto import Paging
from coach.api.chat.models import ChatModel
from coach.api.chat.schemas import ChatTitleRequest, AllChatWrapper, AllChatResponse
from coach.core.wrappers import CoachResponseWrapper


@chat_router.get('/all')
async def get_all_chats(
        pageSize: Optional[int] = Query(10, description="Number of objects to return per page"),
        pageIndex: Optional[int] = Query(0, description="Page index to retrieve"),
) -> AllChatWrapper:
    chats, total_count = await get_all_chats_obj(pageSize, pageIndex)
    response = AllChatResponse(
        paging=Paging(pageSize=pageSize, pageIndex=pageIndex, totalCount=total_count),
        data=chats
    )
    return AllChatWrapper(data=response)


@chat_router.get('/{chatId}')
async def get_chat(
        chatId: str,
) -> CoachResponseWrapper[ChatModel]:
    chat = await get_chat_obj(chatId)
    return CoachResponseWrapper(data=chat)


@chat_router.delete('/{chatId}')
async def delete_chat(
        chatId: str,
) -> CoachResponseWrapper:
    await delete_chat_obj(chatId)
    return CoachResponseWrapper()


@chat_router.patch('/{chatId}/title')
async def update_chat_title(
        chatId: str,
        chat: ChatTitleRequest,
) -> CoachResponseWrapper[ChatModel]:
    chat = await update_chat_obj_title(chatId, chat)
    return CoachResponseWrapper(data=chat)


@chat_router.post('')
async def create_chat(
) -> CoachResponseWrapper[ChatModel]:
    chat = await create_chat_obj()
    return CoachResponseWrapper(data=chat)
