from coach.api.agent import agent_router
from coach.api.agent.agent import CoachAgent
from coach.api.agent.db_requests import get_message_history
from coach.api.agent.utils import get_amount_of_docs, get_last_5_messages
from coach.api.chat.dto import Paging
from coach.api.chat.schemas import AgentResponse, PromptTextRequest, AllMessagesResponse, AmountOfDocumentsResponse
from coach.api.chat.utils import prepare_api_messages
from coach.core.wrappers import CoachResponseWrapper


@agent_router.get('/{chatId}/all')
async def get_all_chat_messages(
        chatId: str,
) -> CoachResponseWrapper[AllMessagesResponse]:
    messages = await get_message_history(chatId)
    messages = prepare_api_messages(messages.messages)
    response = AllMessagesResponse(
        paging=Paging(pageSize=len(messages), pageIndex=0, totalCount=len(messages)),
        data=messages
    )
    return CoachResponseWrapper(data=response)


@agent_router.post("/{chatId}")
async def create_message(
    chatId: str,
    prompt_request: PromptTextRequest,
) -> CoachResponseWrapper[AgentResponse]:
    last_5_msg = get_last_5_messages(chatId),
    message_history = await get_message_history(chatId)
    agent = CoachAgent(message_history, prompt_request.promptTemplate, last_5_msg)
    response = await agent.run(prompt_request.text)
    return CoachResponseWrapper(data=AgentResponse(text=response))


@agent_router.get('/documents')
async def get_amount_of_documents() -> CoachResponseWrapper[AmountOfDocumentsResponse]:
    amount_of_documents = await get_amount_of_docs()
    return CoachResponseWrapper(data=AmountOfDocumentsResponse(amountOfDocuments=amount_of_documents))
