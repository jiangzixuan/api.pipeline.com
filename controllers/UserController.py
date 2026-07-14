from services import UserService
from models.ResponseModel import ResponseModel

def UpdateAvatarAndNickname(openId:str="", avatarUrl:str="", nickName:str=""):
    res = UserService.UpdateAvatarAndNickname(openId, avatarUrl, nickName)
    result = ResponseModel()
    result.code = 200
    result.msg = "success"
    result.data = res
    return result

def UpdateNickName(openId:str="", nickName:str=""):
    res = UserService.UpdateNickName(openId, nickName)
    result = ResponseModel()
    result.code = 200
    result.msg = "success"
    result.data = res
    return result