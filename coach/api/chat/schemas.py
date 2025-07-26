from pydantic import BaseModel

from coach.api.chat.dto import Paging, Message
from coach.api.chat.models import ChatModel
from coach.core.wrappers import CoachResponseWrapper


class PlainTextRequest(BaseModel):
    text: str


class AgentResponse(BaseModel):
    text: str | None = None
    moduleResponse: dict | None = None
    products: list[dict] | None = None


class AllMessagesResponse(BaseModel):
    paging: Paging
    data: list[Message]


class AllChatResponse(BaseModel):
    paging: Paging
    data: list[ChatModel]


class AllChatWrapper(CoachResponseWrapper[AllChatResponse]):
    pass


class ChatTitleRequest(BaseModel):
    title: str
