from pydantic import BaseModel, Field
from typing import Optional, List

class LLMCallRecordModel(BaseModel):
    OpenId:Optional[str]= Field(
        ""
    )
    FunctionName:Optional[str]= Field(
        ""
    )
    CallMsg:Optional[str]= Field(
        ""
    )
    CallResult:Optional[str]= Field(
        ""
    )