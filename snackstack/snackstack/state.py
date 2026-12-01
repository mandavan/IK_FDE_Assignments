import operator
from typing import Annotated, List, Literal, TypedDict
from langchain_core.messages import AnyMessage
from pydantic import BaseModel, Field

class StackState(TypedDict):
    #conversations
    messages: Annotated[list[AnyMessage], operator.add]
    user_query: str
    route: str
    menu_response: AnyMessage
    order_response: AnyMessage
    final_answer: str

