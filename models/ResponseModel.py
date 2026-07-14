from pydantic import BaseModel, Field
from typing import Optional, List, TypeVar

T = TypeVar('T')

class ResponseModel(BaseModel):
    code:int= Field(
        0
    )
    data:Optional[T]= None

    msg:Optional[str]= Field(
        ""
    )