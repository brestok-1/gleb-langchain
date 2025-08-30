from functools import lru_cache


class VectorSearchPrompt:
    prompt = """## Task
    
You must analyze attached files and extract information relevant to the input query. The extracted information must contain an explicit answer to the provided input query. You are not allowed to modify the files content, but only provide the most accurate answer possible.

## Input Query

{input_query}"""


class CoachPrompts:
    vector_search = VectorSearchPrompt()

@lru_cache()
def get_prompts() -> CoachPrompts:
    return CoachPrompts()


coach_prompts = get_prompts()
