import json
import requests
from models.UserModel import UserModel,UserTokenModel
from services import UserService
from utils.Encrypt import md5
from datetime import datetime

appid = "wx49fab0de64634075"
secret = "721bf189d199b3bddce1cbf6f9a6bc35"
grant_type = 'authorization_code'

def getWXCode2Session(code:str):
    url = f"https://api.weixin.qq.com/sns/jscode2session?appid={appid}&secret={secret}&js_code={code}&grant_type={grant_type}"
    response = requests.get(url)

    result = {}

    if response.status_code == 200:
        userjson = json.loads(response.text)
        openId = userjson['openid']
        session_key = userjson['session_key']

        userModel = UserService.GetUserInfo(openId)
        if(userModel == None):
            #注册用户
            userModel = UserModel(
                openId = openId,
                nickName = "",
                mobile = "",
                avatarUrl = "../../images/icon/defaultavatar.png"
            )
            UserService.RegisterUser(userModel)
        else:
            #更新最后登录时间
            UserService.UpdateLastLoginTime(openId)
        
        #生成token并保存
        token_value = f"{openId}_{session_key}"
        token = md5(text=token_value)
        current_time = datetime.now()
        time_str = current_time.strftime("%Y-%m-%d %H:%M:%S")
        tokenModel = UserTokenModel(openId = openId, session_key=session_key, token=token, createTime=time_str)
        UserService.SaveUserToken(tokenModel)

        result['nickName'] = userModel.nickName
        result['avatarUrl'] = userModel.avatarUrl
        result['mobile'] = userModel.mobile
        result['openid'] = openId
        result['session_key'] = session_key
        result['token'] = token

    result['status_code'] = response.status_code
    jsondatar = json.dumps(result, ensure_ascii = False)
    return jsondatar
