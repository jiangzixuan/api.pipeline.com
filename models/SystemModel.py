from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

class DictionaryModel(BaseModel):
    code:Optional[int]= Field(
        0
    )
    name:Optional[str]= Field(
        ""
    )