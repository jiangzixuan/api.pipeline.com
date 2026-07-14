from pydantic import BaseModel, Field
from typing import Optional, List

class UserModel(BaseModel):
    openId:Optional[str]= Field(
        ""
    )
    nickName:Optional[str]= Field(
        ""
    )
    mobile:Optional[str]= Field(
        ""
    )
    avatarUrl:Optional[str]= Field(
        ""
    )
    gender:Optional[int]= Field(
        0,
        ge=0,  # 大于等于0
        le=2
    )

class UserTokenModel(BaseModel):
    openId:str= Field(
        ...
    )
    session_key: str= Field(
        ""
    )
    token:str= Field(
        ""
    )
    createTime: str = Field(
        ""
    )