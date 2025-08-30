from coach.core.config import settings


async def get_amount_of_docs() -> int:
    files = settings.OPENAI_CLIENT.vector_stores.files.list(
        vector_store_id=settings.VS_ID
    )
    return len([file async for file in files])



