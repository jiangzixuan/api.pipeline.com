from models.UserModel import UserModel, UserTokenModel
from utils.MysqlUtil import MySQLUtil
import json

def RegisterUser(registerMsg: UserModel):
    with MySQLUtil() as mysql:
        rowCount = mysql.execute("insert into sys_users (OpenId, NickName, Mobile, AvatarUrl, Gender, CreateTime, LastLoginTime) values (%s, %s, %s, %s, %s, NOW(), NOW())", (registerMsg.openId, registerMsg.nickName, registerMsg.mobile, registerMsg.avatarUrl, registerMsg.gender))
        
        return rowCount

def IsUserRegistered(openId:str):
    with MySQLUtil() as mysql:
        row = mysql.query("SELECT OpenId FROM sys_users where OpenId = %s limit 1", (openId))
        if(len(row) >= 1):
            return True
        else:
            return False

def UpdateLastLoginTime(openId:str):
    with MySQLUtil() as mysql:
        rowCount = mysql.execute("update sys_users set LastLoginTime = NOW() where OpenId = %s", (openId))
        
        return rowCount

def GetUserInfo(openId:str):
    with MySQLUtil() as mysql:
        row = mysql.query("SELECT OpenId, NickName, Mobile, AvatarUrl, Gender, CreateTime, LastLoginTime FROM sys_users where OpenId = %s limit 1", (openId))
        
        if(len(row) >= 1):
            u = UserModel()
            u.openId = row[0][0]
            u.nickName = row[0][1]
            u.mobile = row[0][2]
            u.avatarUrl = row[0][3]
            return u
        return None

def SaveUserToken(token: UserTokenModel):
    with MySQLUtil() as mysql:
        rowCount = mysql.execute("insert into sys_user_token (OpenId, Session_Key, Token, Status, CreateTime) values (%s, %s, %s, 1, %s) on duplicate key update Session_Key = %s, Token = %s, UpdateTime = %s", (token.openId, token.session_key, token.token, token.createTime, token.session_key, token.token, token.createTime))

        return rowCount

def GetToken(token:str):
    with MySQLUtil() as mysql:
        row = mysql.query("SELECT OpenId, Session_Key, Token, CreateTime FROM sys_user_token where token = %s and Status = 1 limit 1", (token))
        jsondatar=""
        if(len(row) >= 1):
            result = {}
            result['OpenId'] = row[0][0]
            result['Session_Key'] = row[0][1]
            result['Token'] = row[0][2]
            result['CreateTime'] = row[0][3]
            jsondatar = json.dumps(result, ensure_ascii = False)

        return jsondatar


def UpdateAvatarAndNickname(openId:str="", avatarUrl:str="", nickName:str=""):
    with MySQLUtil() as mysql:
        rowCount = mysql.execute("update sys_users set AvatarUrl = %s, NickName = %s where OpenId = %s", (avatarUrl, nickName, openId))

        return rowCount
    
def UpdateNickName(openId:str="", nickName:str=""):
    with MySQLUtil() as mysql:
        rowCount = mysql.execute("update sys_users set NickName = %s where OpenId = %s", (nickName, openId))

        return rowCount
    