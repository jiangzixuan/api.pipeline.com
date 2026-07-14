from fastapi import APIRouter, Request, Depends, UploadFile, File, Form
from pydantic import BaseModel
from controllers import UserController, FileController
from Filter import verify_access

router = APIRouter(prefix="/api/user", tags=["user"])

@router.post("/updateavatar")
@verify_access()
async def update_avatar(request: Request, openId: str = Form(...), file: UploadFile = File(...), nickName: str = Form(""), sign: str = Form(...)):
    filepath = await FileController.upload_pic("avater", file)
    ret = UserController.UpdateAvatarAndNickname(openId, filepath, nickName)
    ret.data = filepath
    return ret

class UpdateNicknameRequest(BaseModel):
    openId: str
    nickName: str
    sign: str
@router.post("/updatenickname")
@verify_access()
async def update_nickname(request: Request, body: UpdateNicknameRequest):
    return UserController.UpdateNickName(body.openId, body.nickName)

